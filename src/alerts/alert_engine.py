from src.database.read_metrics import load_metrics


CPU_THRESHOLD = 85
MEMORY_THRESHOLD = 85
LATENCY_THRESHOLD = 400
DB_CONNECTION_THRESHOLD = 700


def generate_alerts():

    df = load_metrics()

    alerts = []

    for _, row in df.iterrows():

        if row["cpu_usage"] > CPU_THRESHOLD:
            alerts.append(
                f"CPU Alert | {row['server_id']} | CPU={row['cpu_usage']}"
            )

        if row["memory_usage"] > MEMORY_THRESHOLD:
            alerts.append(
                f"Memory Alert | {row['server_id']} | Memory={row['memory_usage']}"
            )

        if row["request_latency_ms"] > LATENCY_THRESHOLD:
            alerts.append(
                f"Latency Alert | {row['server_id']} | Latency={row['request_latency_ms']}"
            )

        if row["database_connections"] > DB_CONNECTION_THRESHOLD:
            alerts.append(
                f"DB Connection Alert | {row['server_id']} | Connections={row['database_connections']}"
            )

        if row["failure_event"] == 1:
            alerts.append(
                f"FAILURE EVENT | {row['server_id']}"
            )

    return alerts


if __name__ == "__main__":

    alerts = generate_alerts()

    print()
    print(f"Total Alerts: {len(alerts)}")
    print()

    for alert in alerts[:20]:
        print(alert)