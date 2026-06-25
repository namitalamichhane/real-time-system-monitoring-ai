import streamlit as st


def recent_events_table(df, rows=20):
    st.dataframe(df.tail(rows), use_container_width=True)


def generic_table(df):
    st.dataframe(df, use_container_width=True)