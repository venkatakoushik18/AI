import cv2
import os
import numpy as np
import pickle
from PIL import Image

DATASET_PATH = "data/customers"
TRAINER_PATH = "data/trainer/trainer.yml"
LABELS_PATH = "data/trainer/labels.pkl"

# Safe face detector loader
try:
    cascade_path = getattr(cv2.data, 'haarcascades', '') + "haarcascade_frontalface_default.xml"
    if os.path.exists(cascade_path):
        detector = cv2.CascadeClassifier(cascade_path)
    else:
        detector = None
except Exception:
    detector = None

# LBPH Recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()


def train_model():
    """
    Scan all images in data/customers/, detect faces,
    train the LBPH recognizer, and save trainer.yml + labels.pkl.
    Returns a result dict with status and details.
    """
    if detector is None:
        return {"status": "error", "message": "Haar cascade face detector not available"}

    if not os.path.exists(DATASET_PATH):
        return {"status": "error", "message": f"Dataset path '{DATASET_PATH}' does not exist"}

    faces = []
    ids = []
    label_ids = {}
    current_id = 0

    image_files = [f for f in os.listdir(DATASET_PATH)
                   if f.lower().endswith(('.jpg', '.jpeg', '.png'))]

    if not image_files:
        return {"status": "error", "message": "No images found in dataset"}

    for image_name in image_files:
        image_path = os.path.join(DATASET_PATH, image_name)
        name = os.path.splitext(image_name)[0]

        if name not in label_ids:
            label_ids[name] = current_id
            current_id += 1

        label_id = label_ids[name]

        image = Image.open(image_path).convert("L")
        image_np = np.array(image, "uint8")

        detected_faces = detector.detectMultiScale(image_np)

        for (x, y, w, h) in detected_faces:
            faces.append(image_np[y:y+h, x:x+w])
            ids.append(label_id)

    if len(faces) == 0:
        return {
            "status": "warning",
            "message": "No faces detected in any of the uploaded images. "
                       "Please upload a clear, front-facing photo."
        }

    recognizer.train(faces, np.array(ids))

    os.makedirs("data/trainer", exist_ok=True)
    recognizer.save(TRAINER_PATH)

    with open(LABELS_PATH, "wb") as f:
        pickle.dump(label_ids, f)

    return {
        "status": "success",
        "message": "Model trained successfully",
        "total_faces": len(faces),
        "total_people": len(label_ids),
        "labels": label_ids
    }