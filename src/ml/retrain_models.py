from src.ml.train_failure_model import train_models
from src.ml.train_anomaly_model import train_anomaly_model


def retrain_all_models():
    print("Starting model retraining...")
    print()

    print("Training failure prediction model...")
    train_models()

    print()
    print("Training anomaly detection model...")
    train_anomaly_model()

    print()
    print("All models retrained successfully.")


if __name__ == "__main__":
    retrain_all_models()