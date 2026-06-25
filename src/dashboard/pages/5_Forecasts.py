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

from src.ml.forecast_metrics import forecast_metric
from src.dashboard.styles.theme import apply_theme
from src.dashboard.components.charts import forecast_chart
from src.dashboard.components.tables import generic_table


st.set_page_config(page_title="Forecasts", layout="wide")
apply_theme()

st.title("Metric Forecasts")

metric = st.selectbox(
    "Select metric",
    ["cpu_usage", "memory_usage", "database_connections", "request_latency_ms"]
)

forecast_df = forecast_metric(metric, periods=10)

generic_table(forecast_df)

if forecast_df["will_exceed_threshold"].any():
    first = forecast_df[forecast_df["will_exceed_threshold"]].iloc[0]
    st.error(
        f"{metric} is expected to exceed threshold at future step "
        f"{int(first['future_step'])}. Predicted value: {first['predicted_value']}."
    )
else:
    st.success(f"{metric} is not expected to exceed threshold in the next 10 steps.")

forecast_chart(forecast_df, metric)