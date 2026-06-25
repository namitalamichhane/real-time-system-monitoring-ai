import random
from datetime import datetime


def clamp(value, min_value=0, max_value=100):
    return max(min_value, min(value, max_value))


def generate_metric_event(server_id, event_number=0):
    """
    Create one realistic synthetic monitoring event.
    """

    trend = event_number * 0.01
    daily_pattern = 10 * random.random()

    cpu_usage = 45 + trend + daily_pattern + random.uniform(-8, 8)
    memory_usage = 50 + trend * 0.8 + (cpu_usage * 0.15) + random.uniform(-6, 6)
    disk_usage = 60 + event_number * 0.002 + random.uniform(-3, 3)

    database_connections = int(
        250 + trend * 4 + cpu_usage * 3 + random.uniform(-50, 50)
    )

    request_latency_ms = (
        100 + cpu_usage * 3 + memory_usage * 1.5 + random.uniform(-40, 80)
    )

    error_rate = 0.01 + (cpu_usage / 1000) + random.uniform(0, 0.03)

    if random.random() < 0.05:
        cpu_usage += random.uniform(25, 40)
        memory_usage += random.uniform(15, 25)
        request_latency_ms += random.uniform(150, 400)
        error_rate += random.uniform(0.05, 0.15)

    cpu_usage = round(clamp(cpu_usage), 2)
    memory_usage = round(clamp(memory_usage), 2)
    disk_usage = round(clamp(disk_usage), 2)
    database_connections = max(0, database_connections)
    request_latency_ms = round(max(0, request_latency_ms), 2)
    error_rate = round(min(max(error_rate, 0), 1), 4)

    failure_event = int(
        (
            cpu_usage > 88
            and request_latency_ms > 380
        )
        or (
            memory_usage > 90
            and error_rate > 0.08
        )
        or database_connections > 850
    )

    # Introduce 3% random label noise to better simulate real-world data
    if random.random() < 0.03:
        failure_event = 1 - failure_event  # <-- Ensure this line has 8 spaces of indentation

    return {
        "timestamp": datetime.utcnow().isoformat(),
        "server_id": server_id,
        "cpu_usage": cpu_usage,
        "memory_usage": memory_usage,
        "disk_usage": disk_usage,
        "database_connections": database_connections,
        "request_latency_ms": request_latency_ms,
        "error_rate": error_rate,
        "failure_event": failure_event
    }