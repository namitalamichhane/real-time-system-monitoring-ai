from sklearn.model_selection import train_test_split

from src.database.read_metrics import load_metrics


FEATURE_COLUMNS = [
    "cpu_usage",
    "memory_usage",
    "disk_usage",
    "database_connections",
    "request_latency_ms",
    "error_rate"
]

TARGET_COLUMN = "failure_event"


def prepare_training_data():
    df = load_metrics()

    df = df.dropna(subset=FEATURE_COLUMNS + [TARGET_COLUMN])

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    return X_train, X_test, y_train, y_test


if __name__ == "__main__":
    X_train, X_test, y_train, y_test = prepare_training_data()

    print("Training data prepared successfully.")
    print(f"X_train shape: {X_train.shape}")
    print(f"X_test shape: {X_test.shape}")
    print(f"y_train shape: {y_train.shape}")
    print(f"y_test shape: {y_test.shape}")
    print()
    print("Target distribution in training set:")
    print(y_train.value_counts())