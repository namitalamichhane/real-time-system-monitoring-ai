import plotly.express as px
import streamlit as st


def cpu_trend_chart(df):
    fig = px.line(
        df,
        x="timestamp",
        y="cpu_usage",
        color="server_id",
        title="CPU Usage Over Time"
    )
    st.plotly_chart(fig, use_container_width=True)


def resource_usage_chart(df):
    avg_df = df.groupby("server_id")[
        ["cpu_usage", "memory_usage", "disk_usage"]
    ].mean().reset_index()

    fig = px.bar(
        avg_df,
        x="server_id",
        y=["cpu_usage", "memory_usage", "disk_usage"],
        barmode="group",
        title="Average Resource Usage by Server"
    )
    st.plotly_chart(fig, use_container_width=True)


def failure_chart(df):
    failure_df = df.groupby("server_id")["failure_event"].sum().reset_index()

    fig = px.bar(
        failure_df,
        x="server_id",
        y="failure_event",
        title="Failure Events by Server"
    )
    st.plotly_chart(fig, use_container_width=True)


def forecast_chart(forecast_df, metric_name):
    fig = px.line(
        forecast_df,
        x="future_step",
        y="predicted_value",
        title=f"{metric_name} Forecast"
    )
    st.plotly_chart(fig, use_container_width=True)