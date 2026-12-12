import cv2
import mediapipe as mp

mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Camera could not be opened")
    exit()

print("Eye detection started")
print("Press Q to exit")

while True:
    ret, frame = camera.read()

    if not ret:
        print("Could not read camera")
        break

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb_frame)

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:

            # Left eye landmarks
            left_eye = [33, 160, 158, 133, 153, 144]

            # Right eye landmarks
            right_eye = [362, 385, 387, 263, 373, 380]

            h, w, _ = frame.shape

            # Draw points around both eyes
            for index in left_eye:
                x = int(face_landmarks.landmark[index].x * w)
                y = int(face_landmarks.landmark[index].y * h)
                cv2.circle(frame, (x, y), 3, (0, 255, 0), -1)

            for index in right_eye:
                x = int(face_landmarks.landmark[index].x * w)
                y = int(face_landmarks.landmark[index].y * h)
                cv2.circle(frame, (x, y), 3, (0, 255, 0), -1)

    cv2.imshow("Eye Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
face_mesh.close()
cv2.destroyAllWindows()