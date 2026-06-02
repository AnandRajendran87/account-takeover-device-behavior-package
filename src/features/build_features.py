import pandas as pd

def build_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["high_login_velocity_flag"] = (df["login_attempts_1h"] >= 5).astype(int)
    df["new_device_flag"] = (df["device_age_days"] <= 2).astype(int)
    df["proxy_risk_flag"] = (df["proxy_risk_score"] >= 0.7).astype(int)
    df["behavioral_mismatch_flag"] = (df["behavioral_anomaly_score"] >= 0.7).astype(int)
    df["impossible_travel_flag"] = (df["travel_distance_km"] >= 800).astype(int)
    return df
