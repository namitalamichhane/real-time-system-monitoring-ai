import sys
from pathlib import Path

# Find the project root directory safely without crashing on shallow container paths
current_path = Path(__file__).resolve()
try:
    project_root = current_path.parents[2] if len(current_path.parents) > 2 else current_path.parent
except IndexError:
    project_root = Path.cwd()

if str(project_root) not in sys.path:
    sys.path.append(str(project_root))

import streamlit as st

from src.dashboard.styles.theme import apply_theme
from src.dashboard.components.cards import hero, feature_card, section_title


st.set_page_config(
    page_title="System Monitoring AI",
    layout="wide"
)

apply_theme()

hero(
    " Real-Time System Monitoring AI",
    """
    A production-style data engineering and machine learning platform that ingests
    infrastructure metrics, validates events, stores telemetry, detects anomalies,
    predicts failures, forecasts risk, and exposes results through APIs and dashboards.
    """
)

col1, col2, col3 = st.columns(3)

with col1:
    feature_card(
        " Streaming Pipeline",
        """
        Synthetic telemetry generation, event ingestion, validation,
        and database storage designed to simulate real monitoring workflows.
        """
    )

with col2:
    feature_card(
        " AI Predictions",
        """
        XGBoost failure prediction and Isolation Forest anomaly detection
        identify risky system behavior from live infrastructure metrics.
        """
    )

with col3:
    feature_card(
        " Forecasting",
        """
        Forecasts future metric behavior and warns when CPU, memory,
        latency, or database connections may exceed operational thresholds.
        """
    )

section_title("System Architecture")

st.code(
    """
Synthetic Generator
        ↓
Event Stream
        ↓
Consumer + Validation
        ↓
MySQL Storage
        ↓
Alert Engine + ML Models
        ↓
FastAPI Backend
        ↓
Streamlit Monitoring Dashboard
    """,
    language="text"
)

section_title("Portfolio Value")

st.markdown(
    """
    This project demonstrates practical experience with:

    - Data engineering pipelines
    - SQL database integration
    - Event validation and monitoring logic
    - Machine learning model training and inference
    - Backend API development
    - Dashboard development
    - Production-style architecture thinking
    """
)

st.success("Use the sidebar to navigate through metrics, alerts, predictions, forecasts, and model performance.")