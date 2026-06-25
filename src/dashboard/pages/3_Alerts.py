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

from src.alerts.alert_engine import generate_alerts
from src.dashboard.styles.theme import apply_theme


st.set_page_config(page_title="Alerts", layout="wide")
apply_theme()

st.title("Operational Alerts")

alerts = generate_alerts()

st.metric("Total Alerts", len(alerts))

for alert in alerts[:100]:
    st.warning(alert)