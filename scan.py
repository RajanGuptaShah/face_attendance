import cv2
import numpy as np

from camera import get_frame, detect_faces, release_camera
from preprocessing import normalize_face
from recognize import get_embedding
from database import get_all_users
from attendance import process_attendance


THRESHOLD = 0.6


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def recognize_loop():

    users = get_all_users()

    if len(users) == 0:
        print("No users registered.")
        return

    print("[INFO] Starting attendance scan...")

    while True:

        ret, frame = get_frame()
        if not ret:
            continue

        faces, boxes = detect_faces(frame)

        for (x, y, w, h), face in zip(boxes, faces):

            face = normalize_face(face)
            emb = get_embedding(face)

            if emb is None:
                continue

            best_score = 0
            best_user = None

            for u in users:
                score = cosine_similarity(emb, np.array(u["embedding"]))

                if score > best_score:
                    best_score = score
                    best_user = u

            if best_score > THRESHOLD:

                status = process_attendance(best_user["id"])
                label = f"{best_user['name']} | {status}"

            else:
                label = "Unknown"

            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(
                frame,
                label,
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

        cv2.imshow("Attendance Scanner", frame)

        if cv2.waitKey(1) == 27:
            break

    release_camera()


if __name__ == "__main__":
    recognize_loop()
