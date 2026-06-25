import joblib
import pandas as pd

from src.ml.prepare_training_data import FEATURE_COLUMNS


MODEL_PATH = "models/anomaly_detection_model.joblib"


def load_anomaly_model():
    return joblib.load(MODEL_PATH)


def predict_anomaly(metric_event):
    model = load_anomaly_model()

    input_df = pd.DataFrame([metric_event])
    input_df = input_df[FEATURE_COLUMNS]

    label = model.predict(input_df)[0]
    score = model.decision_function(input_df)[0]

    return {
        "anomaly_label": int(label),
        "is_anomaly": bool(label == -1),
        "anomaly_score": round(float(score), 4)
    }


if __name__ == "__main__":
    sample_event = {
        "cpu_usage": 95,
        "memory_usage": 90,
        "disk_usage": 80,
        "database_connections": 850,
        "request_latency_ms": 600,
        "error_rate": 0.12
    }

    print(predict_anomaly(sample_event))