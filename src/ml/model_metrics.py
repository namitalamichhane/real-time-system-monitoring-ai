import json
from pathlib import Path
from datetime import datetime


METRICS_PATH = Path("models/model_metrics.json")


def save_model_metrics(metrics):
    METRICS_PATH.parent.mkdir(exist_ok=True)

    metrics["last_updated"] = datetime.utcnow().isoformat()

    with open(METRICS_PATH, "w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=4)

    print(f"Saved model metrics to: {METRICS_PATH}")


def load_model_metrics():
    if not METRICS_PATH.exists():
        return {}

    with open(METRICS_PATH, "r", encoding="utf-8") as file:
        return json.load(file)