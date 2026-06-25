import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))

import streamlit as st

from src.database.read_metrics import load_metrics
from src.alerts.alert_engine import generate_alerts
from src.dashboard.styles.theme import apply_theme
from src.dashboard.components.cards import section_title
from src.dashboard.components.metrics import kpi_row
from src.dashboard.components.charts import resource_usage_chart, failure_chart
from src.dashboard.components.tables import recent_events_table


st.set_page_config(page_title="Overview", layout="wide")
apply_theme()

st.title("Executive Overview")

df = load_metrics()
alerts = generate_alerts()

if df.empty:
    st.error("No monitoring data available.")
    st.stop()

kpi_row(df, alerts)

section_title("Resource Usage")
resource_usage_chart(df)

section_title("Failure Events")
failure_chart(df)

section_title("Recent Events")
recent_events_table(df)