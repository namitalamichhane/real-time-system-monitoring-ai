import json

from src.validation.validator import validate_event


STREAM_FILE = "data/metrics_stream.jsonl"


def consume_events():
    """
    Read events from the stream file and validate each event.
    """

    valid_count = 0
    invalid_count = 0

    with open(STREAM_FILE, "r", encoding="utf-8") as file:
        for line in file:
            event = json.loads(line)

            is_valid, message = validate_event(event)

            if is_valid:
                valid_count += 1
            else:
                invalid_count += 1
                print(f"INVALID EVENT: {message}")
                print(event)

    print()
    print("Consumer finished reading events.")
    print(f"Valid Events: {valid_count}")
    print(f"Invalid Events: {invalid_count}")


if __name__ == "__main__":
    consume_events()