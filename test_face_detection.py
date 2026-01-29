import cv2
from camera import get_frame, detect_faces, release_camera

while True:
    ret, frame = get_frame()
    if not ret:
        break

    faces, boxes = detect_faces(frame)

    for (x, y, w, h) in boxes:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    cv2.imshow("Face Detection", frame)

    if cv2.waitKey(1) == 27:
        break

release_camera()
