import cv2

cap = cv2.VideoCapture(0)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

def get_frame():
    ret, frame = cap.read()
    return ret, frame


def detect_faces(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    detections = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(80, 80)
    )

    faces = []
    boxes = []

    h_img, w_img = gray.shape

    for (x, y, w, h) in detections:
        x2 = min(w_img, x + w)
        y2 = min(h_img, y + h)

        face = frame[y:y2, x:x2]

        if face.size == 0:
            continue

        faces.append(face)
        boxes.append((x, y, w, h))

    return faces, boxes


def release_camera():
    cap.release()
    cv2.destroyAllWindows()
