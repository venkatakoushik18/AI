# pyrefly: ignore [missing-import]
from fastapi import APIRouter, UploadFile, File

from app.services.face_recognition_service import recognize_customer, recognize_from_image

router = APIRouter()


@router.get("/recognize-face")
def recognize_face():
    """Legacy webcam-based face recognition (local desktop only)."""
    recognize_customer()

    return {
        "message": "Face recognition finished."
    }


@router.post("/recognize-face-image")
async def recognize_face_image(file: UploadFile = File(...)):
    """
    Upload a face image and recognize the customer.
    Uses the trained LBPH model to match against registered faces.
    """
    image_bytes = await file.read()
    result = recognize_from_image(image_bytes)

    return result