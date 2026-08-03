import cv2
import pickle
import os
import numpy as np
from PIL import Image
from app.services.database_service import get_customer_by_name

TRAINER_PATH = "data/trainer/trainer.yml"
LABELS_PATH = "data/trainer/labels.pkl"

# Safe loader for face detector
try:
    cascade_path = getattr(cv2.data, 'haarcascades', '') + "haarcascade_frontalface_default.xml"
    if os.path.exists(cascade_path):
        face_detector = cv2.CascadeClassifier(cascade_path)
    else:
        face_detector = None
except Exception:
    face_detector = None

# Safe loader for recognizer
try:
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    if os.path.exists(TRAINER_PATH):
        recognizer.read(TRAINER_PATH)
except Exception:
    recognizer = None

# Safe loader for labels
labels = {}
if os.path.exists(LABELS_PATH):
    try:
        with open(LABELS_PATH, "rb") as f:
            raw_labels = pickle.load(f)
        # raw_labels is {name: id}, we need {id: name}
        labels = {v: k for k, v in raw_labels.items()}
    except Exception:
        labels = {}


def reload_model():
    """
    Reload the trained LBPH model and labels from disk.
    Call this after retraining so the in-memory recognizer
    picks up newly registered customers without restarting the server.
    """
    global recognizer, labels

    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        if os.path.exists(TRAINER_PATH):
            recognizer.read(TRAINER_PATH)
        else:
            recognizer = None
    except Exception:
        recognizer = None

    labels = {}
    if os.path.exists(LABELS_PATH):
        try:
            with open(LABELS_PATH, "rb") as f:
                raw_labels = pickle.load(f)
            labels = {v: k for k, v in raw_labels.items()}
        except Exception:
            labels = {}


def recognize_from_image(image_bytes: bytes):
    """
    Detect and recognize faces from an uploaded image (bytes).
    Returns a list of recognized faces with name and confidence.
    """
    if face_detector is None:
        return {"error": "Face detector not available"}
    if recognizer is None:
        return {"error": "Face recognition model not trained yet. Register a customer with a face photo first."}

    # Decode image from bytes
    np_arr = np.frombuffer(image_bytes, np.uint8)
    frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    if frame is None:
        return {"error": "Could not decode the uploaded image"}

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5
    )

    if len(faces) == 0:
        return {"error": "No face detected in the uploaded image. Please upload a clear front-facing photo."}

    results = []
    for (x, y, w, h) in faces:
        roi = gray[y:y+h, x:x+w]
        id_num, confidence = recognizer.predict(roi)

        if confidence < 80:
            name = labels.get(id_num, "Unknown")
            customer = get_customer_by_name(name)
            if customer:
                results.append({
                    "name": customer.name,
                    "customer_id": customer.customer_id,
                    "confidence": round(100 - confidence, 2),
                    "status": "recognized"
                })
            else:
                results.append({
                    "name": name,
                    "customer_id": None,
                    "confidence": round(100 - confidence, 2),
                    "status": "face_matched_but_not_in_db"
                })
        else:
            results.append({
                "name": "Unknown",
                "customer_id": None,
                "confidence": round(100 - confidence, 2),
                "status": "unknown"
            })

    return {"faces": results, "total_detected": len(faces)}


def recognize_customer():
    """Legacy webcam-based recognition (for local desktop use only)."""
    if not recognizer or not face_detector:
        return {"error": "Face recognition model or cascade classifier not available"}

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        return {"error": "Camera cannot be opened"}

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_detector.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5
        )

        for (x, y, w, h) in faces:
            roi = gray[y:y+h, x:x+w]
            id_num, confidence = recognizer.predict(roi)

            if confidence < 80:
                name = labels.get(id_num, "Unknown")
                customer = get_customer_by_name(name)
                if customer:
                    display_text = f"{customer.name} | ID:{customer.customer_id}"
                else:
                    display_text = "Customer Not Found"
                color = (0, 255, 0)
            else:
                display_text = "Unknown"
                color = (0, 0, 255)

            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            cv2.putText(frame, display_text, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        cv2.imshow("Smart Retail Face Recognition", frame)
        if cv2.waitKey(1) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    return {"status": "Complete"}