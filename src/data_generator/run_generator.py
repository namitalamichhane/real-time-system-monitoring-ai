import json
import random
import time
from pathlib import Path

from config import SERVER_IDS, EVENT_INTERVAL_SECONDS
from generator import generate_metric_event

OUTPUT_FILE = "data/metrics_stream.jsonl"


def run_generator(total_events=5000):
    """
    Generate monitoring events and save them as JSON lines.
    """

    output_path = Path(OUTPUT_FILE)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    print("Starting monitoring data generator...")
    print(f"Writing events to {OUTPUT_FILE}")

    with open(output_path, "a", encoding="utf-8") as file:
        for event_number in range(1, total_events + 1):
            server_id = random.choice(SERVER_IDS)
            event = generate_metric_event(server_id, event_number)

            file.write(json.dumps(event) + "\n")
            file.flush()

            print(f"Event {event_number}: {event}")

            time.sleep(EVENT_INTERVAL_SECONDS)

    print("Finished generating events.")


if __name__ == "__main__":
    run_generator()