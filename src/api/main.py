from fastapi import FastAPI

from src.ml.predict_failure import predict_failure_risk
from src.alerts.alert_engine import generate_alerts
from src.database.read_metrics import load_metrics


app = FastAPI(
    title="Real-Time System Monitoring API",
    description="API for monitoring metrics, alerts, and failure prediction.",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "System Monitoring API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/metrics")
def get_metrics():
    df = load_metrics()
    return df.tail(10).to_dict(orient="records")


@app.get("/alerts")
def get_alerts():
    alerts = generate_alerts()
    return {
        "total_alerts": len(alerts),
        "alerts": alerts[:50]
    }


@app.post("/predict")
def predict(metric_event: dict):
    result = predict_failure_risk(metric_event)
    return result