import streamlit as st


def kpi_row(df, alerts):
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Events", len(df))
    col2.metric("Servers", df["server_id"].nunique())
    col3.metric("Failure Events", int(df["failure_event"].sum()))
    col4.metric("Total Alerts", len(alerts))