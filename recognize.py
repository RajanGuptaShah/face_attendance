from deepface import DeepFace
import numpy as np
import cv2
import uuid
import os

MODEL_NAME = "Facenet"

def get_embedding(face):

    if face is None:
        return None

    if face.shape[0] < 60 or face.shape[1] < 60:
        return None

    # Save temporary file
    temp_name = f"temp_{uuid.uuid4().hex}.jpg"
    cv2.imwrite(temp_name, (face * 255).astype("uint8"))

    try:
        reps = DeepFace.represent(
            img_path=temp_name,
            model_name=MODEL_NAME,
            enforce_detection=False
        )

        embedding = reps[0]["embedding"]

        embedding = np.array(embedding)
        embedding = embedding / np.linalg.norm(embedding)

        return embedding

    except Exception as e:
        print("Embedding error:", e)
        return None

    finally:
        if os.path.exists(temp_name):
            os.remove(temp_name)
