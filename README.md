# 🎯 Face Authentication Attendance System

A real-time AI/ML based face recognition attendance system built with Python, OpenCV, DeepFace (FaceNet), and SQLite.

This project was developed as part of an AI/ML Intern technical assignment to demonstrate:
- Computer vision pipelines
- Deep learning inference
- Real-time systems
- Database integration
- Practical ML deployment

---

## 🚀 Features

- Register new users via webcam
- Live face recognition
- Punch-in / Punch-out attendance
- SQLite database storage
- Lighting normalization
- Real-time processing
- Duplicate attendance prevention

---

## 📁 Project Structure

```
face_attendance/
│── camera.py
│── preprocessing.py
│── recognize.py
│── register.py
│── scan.py
│── database.py
│── attendance.py
│── init_db.py
│── data/
│   └── attendance.db
│── venv/
│── test_camera.py
│── test_embedding.py
│── test_face_detection.py
│── test_preprocessing.py
```

---

## ⚙️ Tech Stack

- Python 3.11
- OpenCV
- DeepFace (FaceNet)
- TensorFlow
- NumPy
- SQLite

---

## 🧠 Model & Approach

### Face Detection
OpenCV Haar Cascade is used for fast and stable real-time face detection.

### Face Recognition
The system uses the pre-trained **FaceNet** deep learning model through DeepFace.

Pipeline:
1. Capture frame
2. Detect face
3. Normalize lighting
4. Generate 128-D embedding
5. Compare with database using cosine similarity
6. Mark attendance if similarity > threshold

Threshold used: **0.6**

---

## 🎯 Training Process

No custom training was performed.

The FaceNet model is pre-trained on millions of face images.

During registration:
- 20 face samples are captured
- Embeddings averaged
- Stored in database

---

## 📊 Accuracy Expectations

- Indoor recognition accuracy: **90–95%**
- Works best for frontal faces
- Dependent on lighting, pose, and camera quality

---

## ⚠️ Known Limitations

- Poor lighting can reduce accuracy
- Extreme face angles
- Occlusions (mask, scarf)
- Similar-looking individuals
- Printed photo spoofing (planned improvement)

---

## ▶️ Setup & Run

### 1️⃣ Clone Repository

```
git clone https://github.com/your-username/face-attendance-system.git
cd face-attendance-system
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Initialize Database

```
python init_db.py
```

---

### 5️⃣ Register Face

```
python register.py
```

---

### 6️⃣ Run Attendance Scanner

```
python scan.py
```

Press **ESC** to exit.

---

## 📈 Future Enhancements

- Liveness detection (blink / depth)
- Web-based dashboard
- Cloud deployment
- Admin panel
- Multi-camera support
- Attendance export

---

## 👤 Author

**Rajan Kumar Gupta**  
B.Tech CSE Student — Lovely Professional University  

---

## 📹 Demo

A short demo video is included in the repository or shared separately showing:
- Registration
- Recognition
- Punch-in / Punch-out
