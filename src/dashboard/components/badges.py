import streamlit as st


def risk_badge(risk_level):
    if risk_level == "HIGH":
        st.error("High failure risk detected.")
    elif risk_level == "MEDIUM":
        st.warning("Medium failure risk detected.")
    else:
        st.success("Low failure risk.")


def anomaly_badge(is_anomaly):
    if is_anomaly:
        st.error("Anomalous system behavior detected.")
    else:
        st.success("System behavior appears normal.")