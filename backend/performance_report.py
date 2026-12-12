import json
import os


EVENT_FILE = "fatigue_events.json"


def generate_report():

    if not os.path.exists(EVENT_FILE):
        print("No fatigue events found.")
        return

    with open(EVENT_FILE, "r") as file:
        events = json.load(file)

    if len(events) == 0:
        print("No fatigue events recorded.")
        return

    total_events = len(events)

    total_blinks = sum(
        event["blink_count"] for event in events
    )

    total_yawns = sum(
        event["yawn_count"] for event in events
    )

    highest_score = max(
        event["drowsiness_score"] for event in events
    )

    print("\n==============================")
    print(" DRIVER PERFORMANCE REPORT")
    print("==============================")

    print(f"Total fatigue events : {total_events}")
    print(f"Total blinks         : {total_blinks}")
    print(f"Total yawns          : {total_yawns}")
    print(f"Highest drowsiness score : {highest_score}")

    print("\nFatigue Events:")
    print("------------------------------")

    for event in events:
        print(f"Time: {event['timestamp']}")
        print(f"Score: {event['drowsiness_score']}")
        print(f"Blinks: {event['blink_count']}")
        print(f"Yawns: {event['yawn_count']}")
        print(f"Safety: {event['safety_message']}")
        print("------------------------------")


if __name__ == "__main__":
    generate_report()