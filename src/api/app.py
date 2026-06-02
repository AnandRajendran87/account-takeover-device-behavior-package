from fastapi import FastAPI
from pydantic import BaseModel
from src.inference.score_session import score_session

app = FastAPI(title="Account Takeover Detection API")

class SessionEvent(BaseModel):
    login_attempts_1h: int
    failed_login_count: int
    device_age_days: int
    proxy_risk_score: float
    ip_reputation_score: float
    travel_distance_km: float
    mfa_failure_count: int
    typing_cadence_deviation: float
    mouse_movement_anomaly: float
    touch_gesture_anomaly: float
    navigation_anomaly_score: float
    transaction_shift_score: float

@app.get("/")
def health_check():
    return {"status": "ok", "service": "account-takeover-device-behavior"}

@app.post("/score-session")
def score(event: SessionEvent):
    return score_session(event.model_dump())
