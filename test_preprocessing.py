import cv2
from camera import get_frame, detect_faces, release_camera
from preprocessing import normalize_face

while True:
    ret, frame = get_frame()
    if not ret:
        break

    faces, boxes = detect_faces(frame)

    for face in faces:
        processed = normalize_face(face)
        cv2.imshow("Normalized Face", processed)

    cv2.imshow("Original", frame)

    if cv2.waitKey(1) == 27:
        break

release_camera()
