import cv2
from camera import get_frame, detect_faces, release_camera
from preprocessing import normalize_face
from recognize import get_embedding

while True:
    ret, frame = get_frame()
    if not ret:
        break

    faces, _ = detect_faces(frame)

    for face in faces:
        face = normalize_face(face)
        emb = get_embedding(face)

        if emb is not None:
            print("Embedding length:", len(emb))

    if cv2.waitKey(1) == 27:
        break

release_camera()
