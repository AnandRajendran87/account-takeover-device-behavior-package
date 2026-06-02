import joblib
import pandas as pd
from src.features.build_features import build_features

FEATURES = [
    "login_attempts_1h", "failed_login_count", "device_age_days", "proxy_risk_score",
    "ip_reputation_score", "travel_distance_km", "mfa_failure_count",
    "typing_cadence_deviation", "mouse_movement_anomaly", "touch_gesture_anomaly",
    "navigation_anomaly_score", "transaction_shift_score",
    "high_login_velocity_flag", "new_device_flag", "proxy_risk_flag",
    "behavioral_mismatch_flag", "impossible_travel_flag"
]

def reason_codes(session: dict) -> list:
    reasons = []
    if session.get("login_attempts_1h", 0) >= 5:
        reasons.append("High login velocity")
    if session.get("device_age_days", 999) <= 2:
        reasons.append("New or unfamiliar device")
    if session.get("proxy_risk_score", 0) >= 0.7:
        reasons.append("High-risk proxy or VPN indicator")
    if session.get("travel_distance_km", 0) >= 800:
        reasons.append("Impossible travel or unusual geography")
    if session.get("behavioral_anomaly_score", session.get("typing_cadence_deviation", 0)) >= 0.7:
        reasons.append("Behavioral biometric mismatch")
    if session.get("transaction_shift_score", 0) >= 0.7:
        reasons.append("Transaction behavior shift")
    return reasons

def score_session(session: dict, model_path: str = "src/models/ato_risk_model.joblib") -> dict:
    model = joblib.load(model_path)
    df = build_features(pd.DataFrame([session]))
    probability = float(model.predict_proba(df[FEATURES])[0][1])
    if probability >= 0.80:
        decision = "BLOCK_OR_TERMINATE_SESSION"
    elif probability >= 0.50:
        decision = "STEP_UP_AUTHENTICATION"
    else:
        decision = "ALLOW_SESSION"
    return {
        "ato_risk_probability": round(probability, 4),
        "decision": decision,
        "reason_codes": reason_codes(session)
    }
