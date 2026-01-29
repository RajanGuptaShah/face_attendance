import cv2
import numpy as np

from camera import get_frame, detect_faces, release_camera
from preprocessing import normalize_face
from recognize import get_embedding
from database import save_user


def register_user():

    name = input("Enter your name: ").strip()

    print("[INFO] Look at the camera... capturing faces.")

    embeddings = []
    collected = 0

    while collected < 20:

        ret, frame = get_frame()
        if not ret:
            continue

        faces, boxes = detect_faces(frame)

        for (x, y, w, h), face in zip(boxes, faces):

            face = normalize_face(face)
            emb = get_embedding(face)

            if emb is None:
                continue

            embeddings.append(emb)
            collected += 1

            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(
                frame,
                f"Captured {collected}/20",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

        cv2.imshow("Register Face", frame)

        if cv2.waitKey(1) == 27:
            break

    cv2.destroyAllWindows()

    if len(embeddings) == 0:
        print("[ERROR] No face captured.")
        return

    avg_embedding = np.mean(embeddings, axis=0)

    save_user(name, avg_embedding)

    print(f"[SUCCESS] {name} registered successfully!")


if __name__ == "__main__":
    register_user()
