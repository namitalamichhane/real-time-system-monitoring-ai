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
import pandas as pd

from src.ml.model_metrics import load_model_metrics
from src.dashboard.styles.theme import apply_theme
from src.dashboard.components.cards import section_title


st.set_page_config(
    page_title="Model Performance",
    layout="wide"
)

apply_theme()

st.title("Model Performance")

metrics = load_model_metrics()

if not metrics:
    st.error("No model metrics found. Please retrain the models.")
    st.stop()

st.caption(f"Last Updated: {metrics.get('last_updated', 'Unknown')}")

for model_name, values in metrics.items():

    if model_name == "last_updated":
        continue

    section_title(model_name.replace("_", " ").title())

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Accuracy", f"{values['accuracy']:.4f}")
    col2.metric("Precision", f"{values['precision']:.4f}")
    col3.metric("Recall", f"{values['recall']:.4f}")
    col4.metric("F1 Score", f"{values['f1_score']:.4f}")

    st.markdown("#### Confusion Matrix")

    cm = pd.DataFrame(
        values["confusion_matrix"],
        index=["Actual 0", "Actual 1"],
        columns=["Predicted 0", "Predicted 1"]
    )

    st.dataframe(cm, use_container_width=True)

    st.divider()