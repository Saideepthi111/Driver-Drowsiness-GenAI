import cv2
import mediapipe as mp
import math
import time

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

camera = cv2.VideoCapture(0)

def distance(p1, p2):
    return math.sqrt(
        (p1.x - p2.x) ** 2 +
        (p1.y - p2.y) ** 2
    )

blink_count = 0
eyes_closed = False
start_time = time.time()

print("Blink detection started")
print("Press Q to exit")

while True:
    ret, frame = camera.read()

    if not ret:
        break

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb_frame)

    if results.multi_face_landmarks:

        face = results.multi_face_landmarks[0]
        landmarks = face.landmark

        # Left eye
        left_vertical = distance(landmarks[159], landmarks[145])
        left_horizontal = distance(landmarks[33], landmarks[133])

        # Right eye
        right_vertical = distance(landmarks[386], landmarks[374])
        right_horizontal = distance(landmarks[362], landmarks[263])

        left_ear = left_vertical / left_horizontal
        right_ear = right_vertical / right_horizontal

        ear = (left_ear + right_ear) / 2

        # Detect closed eyes
        if ear < 0.20:

            if not eyes_closed:
                eyes_closed = True

        else:

            # Count blink when eyes open again
            if eyes_closed:
                blink_count += 1
                eyes_closed = False

        elapsed_time = time.time() - start_time

        # Calculate blinks per minute
        if elapsed_time > 0:
            blink_rate = (blink_count / elapsed_time) * 60
        else:
            blink_rate = 0

        cv2.putText(
            frame,
            f"Blinks: {blink_count}",
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Blink Rate: {blink_rate:.1f}/min",
            (30, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

        if ear < 0.20:
            state = "EYES CLOSED"
        else:
            state = "EYES OPEN"

        cv2.putText(
            frame,
            state,
            (30, 130),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 0),
            2
        )

    cv2.imshow("Blink Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
face_mesh.close()
cv2.destroyAllWindows()