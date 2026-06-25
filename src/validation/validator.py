REQUIRED_FIELDS = [
    "timestamp",
    "server_id",
    "cpu_usage",
    "memory_usage",
    "disk_usage",
    "database_connections",
    "request_latency_ms",
    "error_rate",
    "failure_event"
]


def validate_event(event):
    """
    Validate one monitoring event before it is stored or processed.
    """

    for field in REQUIRED_FIELDS:
        if field not in event:
            return False, f"Missing field: {field}"

    if not 0 <= event["cpu_usage"] <= 100:
        return False, "Invalid CPU value"

    if not 0 <= event["memory_usage"] <= 100:
        return False, "Invalid memory value"

    if not 0 <= event["disk_usage"] <= 100:
        return False, "Invalid disk value"

    if event["database_connections"] < 0:
        return False, "Invalid database connections"

    if event["request_latency_ms"] < 0:
        return False, "Invalid latency"

    if not 0 <= event["error_rate"] <= 1:
        return False, "Invalid error rate"

    if event["failure_event"] not in [0, 1]:
        return False, "Invalid failure event"

    return True, "Valid"
    