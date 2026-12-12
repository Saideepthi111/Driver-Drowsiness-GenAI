import cv2
import mediapipe as mp
import math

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

print("Yawn detection started")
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

        # Mouth vertical distance
        mouth_vertical = distance(
            landmarks[13],
            landmarks[14]
        )

        # Mouth horizontal distance
        mouth_horizontal = distance(
            landmarks[78],
            landmarks[308]
        )

        # Mouth opening ratio
        mouth_ratio = mouth_vertical / mouth_horizontal

        if mouth_ratio > 0.35:
            state = "YAWNING"
        else:
            state = "NORMAL"

        cv2.putText(
            frame,
            state,
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Mouth Ratio: {mouth_ratio:.2f}",
            (30, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

    cv2.imshow("Yawn Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
face_mesh.close()
cv2.destroyAllWindows()