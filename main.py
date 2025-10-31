from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import face_recognition
import numpy as np
import pickle
import cv2
import pandas as pd
import os
from datetime import datetime

# === CONFIGURATION ===
ENCODINGS_FILE = "encodings.pkl"
ATTENDANCE_FILE = "attendance.csv"

# === LOAD ENCODINGS ===
with open(ENCODINGS_FILE, "rb") as f:
    data = pickle.load(f)
known_encodings = data["encodings"]
known_names = data["names"]

# === INITIALIZE APP ===
app = FastAPI(title="Face Verification Attendance API")

# === CORS (allow frontend requests) ===
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # (Later restrict to your Netlify domain)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# === ATTENDANCE FILE SETUP ===
if not os.path.exists(ATTENDANCE_FILE):
    pd.DataFrame(columns=["Name", "Time", "Action"]).to_csv(ATTENDANCE_FILE, index=False)

def record_attendance(name, action="sign_in"):
    df = pd.read_csv(ATTENDANCE_FILE)
    new_entry = pd.DataFrame({
        "Name": [name],
        "Time": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        "Action": [action],
    })
    df = pd.concat([df, new_entry], ignore_index=True)
    df.to_csv(ATTENDANCE_FILE, index=False)

# === ROUTES ===
@app.get("/")
def home():
    return {"message": "Face Verification Attendance API is running."}

@app.get("/employees")
def get_employees():
    return {"employees": known_names}

@app.post("/verify")
async def verify_face(file: UploadFile = File(...)):
    # Read uploaded image
    contents = await file.read()
    np_arr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    # Convert to RGB
    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Detect faces
    locations = face_recognition.face_locations(rgb_img, model='hog')
    encodings = face_recognition.face_encodings(rgb_img, locations)

    if len(encodings) == 0:
        return {"status": "error", "message": "No face detected."}

    face_encoding = encodings[0]
    matches = face_recognition.compare_faces(known_encodings, face_encoding, tolerance=0.5)
    face_distances = face_recognition.face_distance(known_encodings, face_encoding)

    best_match_index = np.argmin(face_distances)
    if matches[best_match_index]:
        name = known_names[best_match_index]
        record_attendance(name, "sign_in")
        return {"status": "success", "name": name, "message": f"Welcome, {name}!"}

    return {"status": "error", "message": "Face not recognized."}
