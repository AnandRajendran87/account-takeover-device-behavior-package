def explain_ato_risk(session: dict) -> dict:
    return {
        "explanation_type": "reason_code_and_feature_attribution_stub",
        "features_reviewed": list(session.keys()),
        "note": "Replace with SHAP or another approved explainability method."
    }
