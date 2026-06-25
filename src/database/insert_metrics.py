import json
import pandas as pd

from src.database.db_connection import get_engine
from src.validation.validator import validate_event


STREAM_FILE = "data/metrics_stream.jsonl"
TABLE_NAME = "system_metrics"


def load_valid_events():
    valid_events = []

    with open(STREAM_FILE, "r", encoding="utf-8") as file:
        for line in file:
            event = json.loads(line)
            is_valid, message = validate_event(event)

            if is_valid:
                valid_events.append(event)
            else:
                print(f"Skipping invalid event: {message}")

    return valid_events


def insert_events_to_mysql():
    events = load_valid_events()

    if not events:
        print("No valid events found.")
        return

    df = pd.DataFrame(events)

    engine = get_engine()

    df.to_sql(
        name=TABLE_NAME,
        con=engine,
        if_exists="append",
        index=False
    )

    print(f"Inserted {len(df)} events into MySQL table: {TABLE_NAME}")


if __name__ == "__main__":
    insert_events_to_mysql()