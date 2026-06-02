import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
from src.features.build_features import build_features

DATA_PATH = "data/sample/sample_ato_events.csv"
MODEL_PATH = "src/models/ato_risk_model.joblib"

FEATURES = [
    "login_attempts_1h", "failed_login_count", "device_age_days", "proxy_risk_score",
    "ip_reputation_score", "travel_distance_km", "mfa_failure_count",
    "typing_cadence_deviation", "mouse_movement_anomaly", "touch_gesture_anomaly",
    "navigation_anomaly_score", "transaction_shift_score",
    "high_login_velocity_flag", "new_device_flag", "proxy_risk_flag",
    "behavioral_mismatch_flag", "impossible_travel_flag"
]

def train():
    df = build_features(pd.read_csv(DATA_PATH))
    X = df[FEATURES]
    y = df["ato_fraud_label"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.30, random_state=42
    )
    model = RandomForestClassifier(n_estimators=200, random_state=42, class_weight="balanced")
    model.fit(X_train, y_train)
    print(classification_report(y_test, model.predict(X_test), zero_division=0))
    joblib.dump(model, MODEL_PATH)

if __name__ == "__main__":
    train()
