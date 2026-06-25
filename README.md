---
title: Real-Time System Monitoring AI
colorFrom: blue
colorTo: purple
sdk: streamlit
sdk_version: 1.37.0
app_file: app.py
pinned: false
---

# Real-Time System Monitoring with AI Predictions

An end-to-end data engineering and machine learning platform that simulates infrastructure monitoring, validates telemetry events, stores operational metrics, detects anomalies, predicts failures, generates alerts, and visualizes insights through a multi-page Streamlit dashboard.

## Live Demo

This app is designed for Hugging Face Spaces.

When running locally, it can connect to MySQL.  
When deployed on Hugging Face Spaces, it automatically falls back to:

```text
data/demo_snapshot.csv