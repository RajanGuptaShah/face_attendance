import cv2
import numpy as np

def apply_gamma(image, gamma=1.2):
    invGamma = 1.0 / gamma
    table = np.array([
        ((i / 255.0) ** invGamma) * 255
        for i in range(256)
    ]).astype("uint8")

    return cv2.LUT(image, table)

def apply_clahe(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(gray)
    return cv2.cvtColor(enhanced, cv2.COLOR_GRAY2BGR)

def normalize_face(face):
    face = cv2.resize(face, (160, 160))
    face = apply_gamma(face)
    face = apply_clahe(face)
    face = face.astype("float32") / 255.0
    return face
