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

from src.database.read_metrics import load_metrics
from src.dashboard.styles.theme import apply_theme
from src.dashboard.components.charts import cpu_trend_chart
from src.dashboard.components.tables import recent_events_table


st.set_page_config(page_title="Live Metrics", layout="wide")
apply_theme()

st.title("Live Metrics")

df = load_metrics()

if df.empty:
    st.error("No metrics available.")
    st.stop()

server = st.selectbox("Select server", ["All"] + sorted(df["server_id"].unique()))

if server != "All":
    df = df[df["server_id"] == server]

cpu_trend_chart(df)
recent_events_table(df, rows=50)