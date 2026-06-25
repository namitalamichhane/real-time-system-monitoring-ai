import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))

import streamlit as st

from src.alerts.alert_engine import generate_alerts
from src.dashboard.styles.theme import apply_theme


st.set_page_config(page_title="Alerts", layout="wide")
apply_theme()

st.title("Operational Alerts")

alerts = generate_alerts()

st.metric("Total Alerts", len(alerts))

for alert in alerts[:100]:
    st.warning(alert)