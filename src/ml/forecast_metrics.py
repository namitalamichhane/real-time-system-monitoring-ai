import pandas as pd

from src.database.read_metrics import load_metrics


THRESHOLDS = {
    "cpu_usage": 90,
    "memory_usage": 90,
    "database_connections": 850,
    "request_latency_ms": 500
}


def forecast_metric(metric_name, periods=10, recent_window=100):
    df = load_metrics()
    df = df.sort_values("timestamp").reset_index(drop=True)

    recent_df = df.tail(recent_window).copy()

    recent_values = recent_df[metric_name].values

    recent_average = recent_df[metric_name].mean()

    recent_trend = (
        recent_values[-1] - recent_values[0]
    ) / max(len(recent_values), 1)

    predictions = []

    last_value = recent_values[-1]

    for step in range(1, periods + 1):
        predicted_value = last_value + (recent_trend * step)

        smoothed_prediction = (predicted_value * 0.7) + (recent_average * 0.3)

        predictions.append(round(smoothed_prediction, 2))

    forecast_df = pd.DataFrame({
        "future_step": range(1, periods + 1),
        "metric": metric_name,
        "predicted_value": predictions
    })

    threshold = THRESHOLDS.get(metric_name)

    if threshold is not None:
        forecast_df["threshold"] = threshold
        forecast_df["will_exceed_threshold"] = forecast_df["predicted_value"] >= threshold
    else:
        forecast_df["threshold"] = None
        forecast_df["will_exceed_threshold"] = False

    return forecast_df


def generate_forecast_message(metric_name, periods=10):
    forecast_df = forecast_metric(metric_name, periods)

    threshold_crossings = forecast_df[forecast_df["will_exceed_threshold"] == True]

    if threshold_crossings.empty:
        return f"{metric_name} is not expected to exceed its threshold in the next {periods} steps."

    first_crossing = threshold_crossings.iloc[0]

    return (
        f"{metric_name} is expected to exceed threshold "
        f"at future step {int(first_crossing['future_step'])}. "
        f"Predicted value: {first_crossing['predicted_value']}."
    )


if __name__ == "__main__":
    forecast = forecast_metric("cpu_usage", periods=10)
    print(forecast)
    print()
    print(generate_forecast_message("cpu_usage", periods=10))