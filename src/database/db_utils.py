from pathlib import Path

import pandas as pd
from sqlalchemy.exc import SQLAlchemyError

from src.database.db_connection import get_engine


DEMO_SNAPSHOT_PATH = Path("data/demo_snapshot.csv")

EXPECTED_COLUMNS = [
    "id",
    "timestamp",
    "server_id",
    "cpu_usage",
    "memory_usage",
    "disk_usage",
    "database_connections",
    "request_latency_ms",
    "error_rate",
    "failure_event",
    "created_at",
]


def load_demo_snapshot() -> pd.DataFrame:
    if DEMO_SNAPSHOT_PATH.exists():
        df = pd.read_csv(DEMO_SNAPSHOT_PATH)

        for column in ["timestamp", "created_at"]:
            if column in df.columns:
                df[column] = pd.to_datetime(df[column], errors="coerce")

        return df

    return pd.DataFrame(columns=EXPECTED_COLUMNS)


def safe_read_sql(query: str) -> pd.DataFrame:
    """
    Try MySQL first. If unavailable, fall back to data/demo_snapshot.csv.

    This allows the same dashboard to run locally with MySQL and on
    Hugging Face Spaces in demo mode without a database server.
    """

    try:
        engine = get_engine()

        with engine.connect() as connection:
            df = pd.read_sql(query, connection)

        return df

    except SQLAlchemyError as error:
        print(f"MySQL unavailable. Loading demo snapshot instead. Error: {error}")
        return load_demo_snapshot()

    except Exception as error:
        print(f"Unexpected database error. Loading demo snapshot instead. Error: {error}")
        return load_demo_snapshot()