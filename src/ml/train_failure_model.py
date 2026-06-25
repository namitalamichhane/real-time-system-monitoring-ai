import joblib
from pathlib import Path

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)
from xgboost import XGBClassifier

from src.ml.prepare_training_data import prepare_training_data
from src.ml.model_metrics import save_model_metrics


MODEL_DIR = Path("models")
MODEL_PATH = MODEL_DIR / "failure_prediction_model.joblib"


def evaluate_model(model_name, y_test, y_pred):
    """
    Calculate and return model evaluation metrics.
    """

    metrics = {
        "accuracy": round(accuracy_score(y_test, y_pred), 4),
        "precision": round(precision_score(y_test, y_pred), 4),
        "recall": round(recall_score(y_test, y_pred), 4),
        "f1_score": round(f1_score(y_test, y_pred), 4),
        "confusion_matrix": confusion_matrix(y_test, y_pred).tolist()
    }

    print()
    print(f"Model: {model_name}")
    print(f"Accuracy:  {metrics['accuracy']}")
    print(f"Precision: {metrics['precision']}")
    print(f"Recall:    {metrics['recall']}")
    print(f"F1 Score:  {metrics['f1_score']}")
    print("Confusion Matrix:")
    print(metrics["confusion_matrix"])

    return metrics


def train_models():
    """
    Train baseline and XGBoost failure prediction models.
    Save the best model and store metrics for dashboard/reporting.
    """

    X_train, X_test, y_train, y_test = prepare_training_data()

    baseline_model = LogisticRegression(max_iter=1000)
    baseline_model.fit(X_train, y_train)
    baseline_preds = baseline_model.predict(X_test)

    baseline_metrics = evaluate_model(
        "Logistic Regression Baseline",
        y_test,
        baseline_preds
    )

    xgb_model = XGBClassifier(
        n_estimators=100,
        max_depth=4,
        learning_rate=0.1,
        eval_metric="logloss",
        random_state=42
    )

    xgb_model.fit(X_train, y_train)
    xgb_preds = xgb_model.predict(X_test)

    xgb_metrics = evaluate_model(
        "XGBoost Failure Prediction Model",
        y_test,
        xgb_preds
    )

    MODEL_DIR.mkdir(exist_ok=True)
    joblib.dump(xgb_model, MODEL_PATH)

    all_metrics = {
        "logistic_regression": baseline_metrics,
        "xgboost_failure_model": xgb_metrics
    }

    save_model_metrics(all_metrics)

    print()
    print(f"Saved best model to: {MODEL_PATH}")


if __name__ == "__main__":
    train_models()