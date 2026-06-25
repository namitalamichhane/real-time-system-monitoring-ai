# Data Schema

## Main Table: system_metrics

This table stores processed system monitoring events.

| Column | Type | Description |
|---|---|---|
| id | integer | Unique row ID |
| timestamp | datetime | Time when the metric was generated |
| server_id | string | Server or machine identifier |
| cpu_usage | float | CPU usage percentage |
| memory_usage | float | Memory usage percentage |
| disk_usage | float | Disk usage percentage |
| network_in | float | Incoming network traffic |
| network_out | float | Outgoing network traffic |
| database_connections | integer | Number of active database connections |
| request_latency_ms | float | API or service latency in milliseconds |
| error_rate | float | Percentage of failed requests |
| failure_event | integer | 1 if a failure occurred, otherwise 0 |
| anomaly_flag | integer | 1 if anomaly detected, otherwise 0 |
| created_at | datetime | Time row was inserted into database |

## Example Event

```json
{
  "timestamp": "2026-06-24T12:00:00",
  "server_id": "server_1",
  "cpu_usage": 78.5,
  "memory_usage": 64.2,
  "disk_usage": 70.1,
  "network_in": 120.5,
  "network_out": 98.3,
  "database_connections": 245,
  "request_latency_ms": 180.6,
  "error_rate": 0.03,
  "failure_event": 0
}