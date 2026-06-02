from src.inference.score_session import reason_codes

def test_new_device_reason_code():
    reasons = reason_codes({
        "login_attempts_1h": 1,
        "device_age_days": 1,
        "proxy_risk_score": 0.1,
        "travel_distance_km": 10,
        "typing_cadence_deviation": 0.1,
        "transaction_shift_score": 0.1
    })
    assert "New or unfamiliar device" in reasons
