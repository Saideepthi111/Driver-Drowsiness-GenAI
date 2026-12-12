import pyttsx3
import time

engine = pyttsx3.init()

engine.setProperty("rate", 160)
engine.setProperty("volume", 1.0)

last_alert_time = 0
alert_interval = 5


def speak_alert(message):

    global last_alert_time

    current_time = time.time()

    if current_time - last_alert_time >= alert_interval:

        engine.say(message)
        engine.runAndWait()

        last_alert_time = current_time


print("Voice alert system started")

speak_alert(
    "Warning. You appear to be feeling drowsy. "
    "Please stay alert and consider taking a short break."
)

print("Voice alert completed")