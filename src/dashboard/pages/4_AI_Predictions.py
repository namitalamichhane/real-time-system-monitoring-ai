import sys
from pathlib import Path

current_path = Path(__file__).resolve()
try:
    project_root = current_path.parents[3] if len(current_path.parents) > 3 else Path.cwd()
except IndexError:
    project_root = Path.cwd()

if str(project_root) not in sys.path:
    sys.path.append(str(project_root))

import streamlit as st

from src.ml.predict_failure import predict_failure_risk
from src.ml.predict_anomaly import predict_anomaly
from src.dashboard.styles.theme import apply_theme
from src.dashboard.components.badges import risk_badge, anomaly_badge


st.set_page_config(page_title="AI Predictions", layout="wide")
apply_theme()

st.title("AI Predictions")

sample_event = {
    "cpu_usage": st.number_input("CPU Usage", value=92.5),
    "memory_usage": st.number_input("Memory Usage", value=88.0),
    "disk_usage": st.number_input("Disk Usage", value=70.0),
    "database_connections": st.number_input("Database Connections", value=750),
    "request_latency_ms": st.number_input("Request Latency MS", value=480.0),
    "error_rate": st.number_input("Error Rate", value=0.09)
}

col1, col2 = st.columns(2)

with col1:
    if st.button("Predict Failure Risk"):
        result = predict_failure_risk(sample_event)
        st.json(result)
        risk_badge(result["risk_level"])

with col2:
    if st.button("Check Anomaly"):
        result = predict_anomaly(sample_event)
        st.json(result)
        anomaly_badge(result["is_anomaly"])