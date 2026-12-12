import json
from datetime import datetime
import os


EVENT_FILE = "fatigue_events.json"


def log_fatigue_event(
    drowsiness_score,
    blink_count,
    yawn_count,
    safety_message
):
    event = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "drowsiness_score": drowsiness_score,
        "blink_count": blink_count,
        "yawn_count": yawn_count,
        "safety_message": safety_message
    }

    if os.path.exists(EVENT_FILE):
        with open(EVENT_FILE, "r") as file:
            events = json.load(file)
    else:
        events = []

    events.append(event)

    with open(EVENT_FILE, "w") as file:
        json.dump(events, file, indent=4)

    print("Fatigue event saved.")