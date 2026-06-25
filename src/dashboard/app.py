import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[2]
sys.path.append(str(project_root))


import streamlit as st
import plotly.express as px

from src.database.read_metrics import load_metrics
from src.alerts.alert_engine import generate_alerts
from src.ml.predict_failure import predict_failure_risk
from src.ml.predict_anomaly import predict_anomaly
from src.ml.forecast_metrics import forecast_metric

st.set_page_config(
    page_title="Real-Time System Monitoring",
    layout="wide"
)

st.title("Real-Time System Monitoring with AI Predictions")

df = load_metrics()

st.subheader("System Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", len(df))
col2.metric("Servers", df["server_id"].nunique())
col3.metric("Failure Events", int(df["failure_event"].sum()))
col4.metric("Avg CPU Usage", round(df["cpu_usage"].mean(), 2))

st.subheader("Recent Metrics")
st.dataframe(df.tail(20))

st.subheader("CPU Usage by Server")

fig = px.line(
    df,
    x="timestamp",
    y="cpu_usage",
    color="server_id",
    title="CPU Usage Over Time"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Alerts")

alerts = generate_alerts()

st.write(f"Total Alerts: {len(alerts)}")

for alert in alerts[:20]:
    st.warning(alert)

st.subheader("AI Failure Prediction")

sample_event = {
    "cpu_usage": st.number_input("CPU Usage", value=92.5),
    "memory_usage": st.number_input("Memory Usage", value=88.0),
    "disk_usage": st.number_input("Disk Usage", value=70.0),
    "database_connections": st.number_input("Database Connections", value=750),
    "request_latency_ms": st.number_input("Request Latency MS", value=480.0),
    "error_rate": st.number_input("Error Rate", value=0.09)
}

if st.button("Predict Failure Risk"):
    result = predict_failure_risk(sample_event)

    st.write(result)

    if result["risk_level"] == "HIGH":
        st.error("High failure risk detected.")
    elif result["risk_level"] == "MEDIUM":
        st.warning("Medium failure risk detected.")
    else:
        st.success("Low failure risk.")

st.subheader("Anomaly Detection")

if st.button("Check Anomaly"):
    anomaly_result = predict_anomaly(sample_event)

    st.write(anomaly_result)

    if anomaly_result["is_anomaly"]:
        st.error("Anomalous system behavior detected.")
    else:
        st.success("System behavior appears normal.")

st.subheader("Metric Forecasting")

metric_to_forecast = st.selectbox(
    "Select metric to forecast",
    ["cpu_usage", "memory_usage", "database_connections", "request_latency_ms"]
)

forecast_df = forecast_metric(metric_to_forecast, periods=10)

st.dataframe(forecast_df)

if forecast_df["will_exceed_threshold"].any():
    first_crossing = forecast_df[forecast_df["will_exceed_threshold"] == True].iloc[0]
    st.error(
        f"{metric_to_forecast} is expected to exceed threshold at future step "
        f"{int(first_crossing['future_step'])}. Predicted value: "
        f"{first_crossing['predicted_value']}."
    )
else:
    st.success(
        f"{metric_to_forecast} is not expected to exceed threshold in the next 10 steps."
    )

forecast_fig = px.line(
    forecast_df,
    x="future_step",
    y="predicted_value",
    title=f"{metric_to_forecast} Forecast"
)

st.plotly_chart(forecast_fig, use_container_width=True)