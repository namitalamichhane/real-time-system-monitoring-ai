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

A production-style **Data Engineering** and **Machine Learning** platform that simulates infrastructure monitoring, processes streaming telemetry, predicts system failures, detects anomalies, and visualizes operational insights through an interactive dashboard.

## Live Demo

Interact with the live machine learning model and telemetry dashboard directly in your browser:  
 [Live Streamlit Dashboard on Hugging Face Spaces](https://huggingface.co/spaces/namitalamichhane/real-time-system-monitoring-ai)

*Original Source Code Repository:* [GitHub Repository](https://github.com/namitalamichhane/real-time-system-monitoring-ai)

---

##  Project Overview

Modern cloud architectures continuously generate operational infrastructure metrics. Monitoring these signals in real time allows operations teams to catch abnormal behaviors before they turn into critical production outages. 

This platform simulates an end-to-end telemetry system. It generates realistic server health variations, validates incoming events, stores metrics, serves predictions via REST APIs, and presents an operational control panel.

### Hybrid Execution Environments
* **Local Mode:** Connects to a local **MySQL** relational database engine to ingest and stream metrics dynamically.
* **Demo Mode (Cloud Fallback):** Automatically shifts to a local `data/demo_snapshot.csv` data pool if MySQL is unreachable. This allows the dashboard to deploy flawlessly to serverless container hosting solutions like **Hugging Face Spaces**.

---

## Features

* **Telemetry Simulation Engine:** Generates realistic multi-variate system health states (CPU, memory, database connections, request latency, disk, and error rates).
* **Data Validation Pipeline:** Enforces schema conformity and data types on data streams prior to database persistence.
* **Resilient Storage Layer:** Context-managed database architecture featuring structured failovers to prevent frontend app crashes.
* **Supervised Failure Prediction:** High-performance **XGBoost Classifier** estimating real-time infrastructure failure risk levels.
* **Unsupervised Anomaly Detection:** **Isolation Forest** pipelines mapping statistical deviations to catch unseen hardware exceptions.
* **Heuristic Alert Framework:** Real-time rule evaluation generating instantaneous operational warnings.
* **Trend Regression Forecasting:** Predictive threshold evaluations mapping exactly when resources are estimated to breach operational safety limits.
* **Model Serving API:** Deployed **FastAPI** layer exposing endpoints for external application inference hooks.
* **Reusable UI Design System:** Clean, unified modular interface layout utilizing cross-page Streamlit components and dark/light responsive viewports.
* **Unified MLOps Workflow:** Automated one-command model calibration framework recording metric history logs.

---

##  Dashboard Navigation

The interactive dashboard is organized into distinct functional operational modules:
* ** Home:** Platform framework documentation, target architecture blueprints, and engineering core value summaries.
* **Executive Overview:** Fleet-wide operational statuses, global KPI scorecards, resource distributions, and historical failure aggregates.
* **Live Metrics:** Real-time streaming data tables capturing the latest validated infrastructure entries.
* **Alerts:** Active telemetry warning logs categorized by severity rules.
* **AI Predictions:** Interactive ML sandbox allowing users to manipulate metric sliders and query live inference probabilities.
* ** Forecasts:** Multi-step forward horizons mapping when metrics are expected to breach server safety thresholds.
* **Model Performance:** Transparent model evaluation panels displaying Precision, Recall, F1-Scores, and real-time confusion matrices read directly from logged run states.

---

## 🛠 Technology Stack

| Category | Technologies |
| :--- | :--- |
| **Language** | Python |
| **Database & Storage** | MySQL, JSON Lines (JSONL), CSV Snapshots |
| **Data Engineering** | ETL Pipelines, Static Schema Validation |
| **Machine Learning** | Scikit-learn, XGBoost Classifier |
| **Anomaly Detection** | Isolation Forest (Unsupervised) |
| **Backend & API Layer** | FastAPI, Uvicorn, REST Architecture |
| **Frontend & UI** | Streamlit, Plotly Express |
| **Model Tracking** | JSON Run Metric Registries, Joblib Serialization |
| **Version Control** | Git, GitHub |

---

## Project Structure

```text
real-time-system-monitoring-ai
│
├── app.py                         # Root entry point for Hugging Face container execution
├── README.md                      # Comprehensive system documentation
├── requirements.txt               # App dependencies and framework packages
│
├── data/
│   └── demo_snapshot.csv          # High-availability data fallback snapshot
│
├── models/
│   ├── anomaly_detection_model.joblib # Serialized Isolation Forest pipeline
│   ├── failure_prediction_model.joblib # Serialized XGBoost Classifier
│   └── model_metrics.json         # Persisted model evaluation registries
│
├── src/
│   ├── alerts/                    # Rule-based processing alert mechanisms
│   ├── api/                       # FastAPI routes, schemas, and endpoint managers
│   ├── consumer/                  # Ingestion streams and tracking components
│   ├── dashboard/                 # Streamlit UI architecture
│   │   ├── components/            # Reusable UI cards, tables, and charting blocks
│   │   ├── pages/                 # Sub-page application modules
│   │   └── styles/                # Global layout configurations and design modules
│   ├── data_generator/            # Synthetic metric simulation scripts
│   ├── database/                  # Connection handlers and execution utilities
│   ├── ml/                        # Model training, scoring, and retraining tasks
│   └── validation/                # Incoming event schema validators
│
└── .gitignore