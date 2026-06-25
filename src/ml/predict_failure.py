import joblib
import pandas as pd

from src.ml.prepare_training_data import FEATURE_COLUMNS


MODEL_PATH = "models/failure_prediction_model.joblib"


def load_model():
    return joblib.load(MODEL_PATH)


def predict_failure_risk(metric_event):
    model = load_model()

    input_df = pd.DataFrame([metric_event])

    input_df = input_df[FEATURE_COLUMNS]

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    if probability >= 0.8:
        risk_level = "HIGH"
    elif probability >= 0.5:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    return {
        "prediction": int(prediction),
        "failure_probability": round(float(probability), 4),
        "risk_level": risk_level
    }


if __name__ == "__main__":

    sample_event = {
        "cpu_usage": 92.5,
        "memory_usage": 88.0,
        "disk_usage": 70.0,
        "database_connections": 750,
        "request_latency_ms": 480.0,
        "error_rate": 0.09
    }

    result = predict_failure_risk(sample_event)

    print(result)