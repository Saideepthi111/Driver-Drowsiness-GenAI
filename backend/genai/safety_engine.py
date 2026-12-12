def generate_safety_message(
    drowsiness_score,
    blink_count,
    yawn_count
):
    if drowsiness_score >= 3:
        return (
            f"Warning: You appear drowsy. "
            f"You recorded {blink_count} blinks and {yawn_count} yawns. "
            f"Please take a break before continuing your journey."
        )

    elif drowsiness_score >= 1:
        return (
            f"Fatigue warning detected. "
            f"You recorded {blink_count} blinks and {yawn_count} yawns. "
            f"Please stay alert and consider taking a short break."
        )

    else:
        return (
            f"You currently appear alert. "
            f"Keep monitoring your fatigue levels while driving."
        )


# Test the safety engine
if __name__ == "__main__":
    message = generate_safety_message(
        drowsiness_score=3,
        blink_count=5,
        yawn_count=2
    )

    print("\nSAFETY ASSISTANT:")
    print(message)