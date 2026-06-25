import joblib
from pathlib import Path

from sklearn.ensemble import IsolationForest

from src.database.read_metrics import load_metrics
from src.ml.prepare_training_data import FEATURE_COLUMNS


MODEL_DIR = Path("models")
MODEL_PATH = MODEL_DIR / "anomaly_detection_model.joblib"


def train_anomaly_model():
    df = load_metrics()

    X = df[FEATURE_COLUMNS].dropna()

    model = IsolationForest(
        n_estimators=100,
        contamination=0.08,
        random_state=42
    )

    model.fit(X)

    anomaly_labels = model.predict(X)
    anomaly_scores = model.decision_function(X)

    total_anomalies = (anomaly_labels == -1).sum()

    MODEL_DIR.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print("Anomaly detection model trained successfully.")
    print(f"Rows used: {len(X)}")
    print(f"Detected anomalies: {total_anomalies}")
    print(f"Saved model to: {MODEL_PATH}")


if __name__ == "__main__":
    train_anomaly_model()