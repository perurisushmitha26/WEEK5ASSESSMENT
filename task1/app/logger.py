import json
import os
from datetime import datetime
from threading import Lock

LOG_FILE = "logs/usage.jsonl"

log_lock = Lock()

os.makedirs("logs", exist_ok=True)


def log_usage(
    provider,
    model,
    input_tokens,
    output_tokens,
    total_tokens,
    cost,
    response_time,
    ttft=None
):

    record = {
        "date": datetime.now().astimezone().isoformat(),
        "provider": provider,
        "model": model,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
        "cost": cost,
        "response_time": response_time,
        "time_to_first_token": ttft
    }

    with log_lock:

        with open(LOG_FILE, "a", encoding="utf-8") as file:

            file.write(
                json.dumps(record) + "\n"
            )

    return record
