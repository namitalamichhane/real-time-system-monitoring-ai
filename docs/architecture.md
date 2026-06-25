# System Architecture

## Project Name

Real-Time System Monitoring with AI Predictions

## Goal

This project simulates a production-style infrastructure monitoring system that ingests real-time server metrics, stores them in a database, detects anomalies, predicts future failures, and displays alerts in a dashboard.

## Architecture Flow

Synthetic Data Generator
→ Kafka Producer
→ Kafka Topic
→ Kafka Consumer
→ Data Validation
→ PostgreSQL
→ Machine Learning Layer
→ FastAPI Service
→ Streamlit Dashboard

## Components

### Synthetic Data Generator

Creates fake system metrics such as CPU usage, memory usage, disk usage, latency, error rate, and database connections.

### Kafka Producer

Sends generated metrics into Kafka as real-time events.

### Kafka Topic

Acts as the streaming channel where metric events are stored temporarily.

### Kafka Consumer

Reads events from Kafka and prepares them for validation and storage.

### Data Validation

Checks whether incoming metric values are valid before saving them.

### PostgreSQL

Stores historical system metrics for analysis and machine learning.

### Machine Learning Layer

Detects anomalies and predicts whether a failure may happen soon.

### FastAPI Service

Exposes predictions and alerts through API endpoints.

### Streamlit Dashboard

Displays live metrics, alerts, forecasts, and model outputs.

## Real-World Mapping

This project is similar to how companies monitor cloud servers, databases, APIs, and infrastructure health. Tools like Kafka, PostgreSQL, APIs, and dashboards are commonly used in production data engineering and monitoring systems.