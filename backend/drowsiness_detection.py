import cv2
import mediapipe as mp
import math
import time
import pyttsx3
import requests

from genai.safety_engine import generate_safety_message
from event_logger import log_fatigue_event


# -------------------------
# VOICE ENGINE
# -------------------------

engine = pyttsx3.init()
engine.setProperty("rate", 160)
engine.setProperty("volume", 1.0)

last_alert_time = 0
alert_interval = 5


# -------------------------
# SEND DATA TO FLASK
# -------------------------

def send_data_to_backend(
    status,
    drowsiness_score,
    blink_count,
    yawn_count,
    safety_message
):
    try:
        requests.post(
            "http://127.0.0.1:5000/api/update",
            json={
                "status": status,
                "drowsiness_score": drowsiness_score,
                "blink_count": blink_count,
                "yawn_count": yawn_count,
                "safety_message": safety_message
            },
            timeout=1
        )

    except requests.RequestException:
        pass


# -------------------------
# VOICE ALERT
# -------------------------

def speak_alert(message):
    global last_alert_time

    current_time = time.time()

    if current_time - last_alert_time >= alert_interval:
        print("VOICE ALERT:", message)

        engine.say(message)
        engine.runAndWait()

        last_alert_time = current_time


# -------------------------
# DISTANCE FUNCTION
# -------------------------

def distance(p1, p2):

    return math.sqrt(
        (p1.x - p2.x) ** 2 +
        (p1.y - p2.y) ** 2
    )


# -------------------------
# MEDIAPIPE FACE MESH
# -------------------------

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)


# -------------------------
# CAMERA
# -------------------------

camera = cv2.VideoCapture(0)

if not camera.isOpened():

    print("Camera could not be opened")

    exit()


# -------------------------
# VARIABLES
# -------------------------

blink_count = 0
yawn_count = 0

eyes_closed = False
yawning = False

closed_start_time = None


# -------------------------
# LAST DATA SENT TO FLASK
# -------------------------

last_status = ""
last_score = -1
last_blink_count = -1
last_yawn_count = -1
last_safety_message = ""


print("Drowsiness detection started")
print("Press Q to exit")


# -------------------------
# MAIN LOOP
# -------------------------

while True:

    ret, frame = camera.read()

    if not ret:

        print("Could not read camera frame")

        break


    # -------------------------
    # CONVERT FRAME
    # -------------------------

    rgb_frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )


    results = face_mesh.process(rgb_frame)

    drowsiness_score = 0


    # Default safety message
    safety_message = (
        "You currently appear alert. "
        "Keep monitoring your fatigue levels."
    )


    # -------------------------
    # FACE DETECTED
    # -------------------------

    if results.multi_face_landmarks:

        face = results.multi_face_landmarks[0]

        landmarks = face.landmark


        # -------------------------
        # EYE DETECTION
        # -------------------------

        left_vertical = distance(
            landmarks[159],
            landmarks[145]
        )

        left_horizontal = distance(
            landmarks[33],
            landmarks[133]
        )


        right_vertical = distance(
            landmarks[386],
            landmarks[374]
        )

        right_horizontal = distance(
            landmarks[362],
            landmarks[263]
        )


        left_ear = (
            left_vertical /
            left_horizontal
        )

        right_ear = (
            right_vertical /
            right_horizontal
        )


        ear = (
            left_ear +
            right_ear
        ) / 2


        # -------------------------
        # EYE CLOSURE
        # -------------------------

        if ear < 0.20:

            if not eyes_closed:

                eyes_closed = True

                closed_start_time = time.time()


            closed_duration = (
                time.time() -
                closed_start_time
            )


            if closed_duration > 2:

                drowsiness_score += 3


        else:

            if eyes_closed:

                blink_count += 1


            eyes_closed = False

            closed_start_time = None


        # -------------------------
        # YAWN DETECTION
        # -------------------------

        mouth_vertical = distance(
            landmarks[13],
            landmarks[14]
        )


        mouth_horizontal = distance(
            landmarks[78],
            landmarks[308]
        )


        mouth_ratio = (
            mouth_vertical /
            mouth_horizontal
        )


        if mouth_ratio > 0.35:

            if not yawning:

                yawning = True

                yawn_count += 1


            drowsiness_score += 2


        else:

            yawning = False


        # -------------------------
        # SAFETY ASSISTANT
        # -------------------------

        if drowsiness_score >= 3:

            status = "DROWSY"


            safety_message = generate_safety_message(
                drowsiness_score,
                blink_count,
                yawn_count
            )


            print(
                "SAFETY ASSISTANT:",
                safety_message
            )


            speak_alert(
                safety_message
            )


            log_fatigue_event(
                drowsiness_score,
                blink_count,
                yawn_count,
                safety_message
            )


        elif drowsiness_score >= 1:

            status = "WARNING"


        else:

            status = "ALERT"


        # -------------------------
        # SEND DATA TO FLASK
        # -------------------------

        if (
            status != last_status
            or drowsiness_score != last_score
            or blink_count != last_blink_count
            or yawn_count != last_yawn_count
            or safety_message != last_safety_message
        ):

            send_data_to_backend(
                status,
                drowsiness_score,
                blink_count,
                yawn_count,
                safety_message
            )


            last_status = status
            last_score = drowsiness_score
            last_blink_count = blink_count
            last_yawn_count = yawn_count
            last_safety_message = safety_message


        # -------------------------
        # DISPLAY STATUS
        # -------------------------

        cv2.putText(
            frame,
            f"Status: {status}",
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )


        cv2.putText(
            frame,
            f"EAR: {ear:.2f}",
            (30, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )


        cv2.putText(
            frame,
            f"Blinks: {blink_count}",
            (30, 125),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )


        cv2.putText(
            frame,
            f"Yawns: {yawn_count}",
            (30, 160),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )


        cv2.putText(
            frame,
            f"Score: {drowsiness_score}",
            (30, 195),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )


    # -------------------------
    # SHOW CAMERA
    # -------------------------

    cv2.imshow(
        "Driver Drowsiness Detection",
        frame
    )


    # -------------------------
    # PRESS Q TO EXIT
    # -------------------------

    if cv2.waitKey(1) & 0xFF == ord("q"):

        break


# -------------------------
# CLEANUP
# -------------------------

camera.release()

face_mesh.close()

cv2.destroyAllWindows()

print("Drowsiness detection stopped.")