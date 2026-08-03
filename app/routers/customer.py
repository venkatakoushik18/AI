from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import shutil
import os

from app.database import get_db
from app.services.customer_service import create_customer
from app.services.train_model import train_model
from app.services.face_recognition_service import reload_model

router = APIRouter()

CUSTOMER_IMAGES_DIR = "data/customers"
os.makedirs(CUSTOMER_IMAGES_DIR, exist_ok=True)


class CustomerRequest(BaseModel):
    name: str
    email: str
    phone: str





@router.post("/register-customer")
def register_customer(
    customer: CustomerRequest,
    db: Session = Depends(get_db)
):

    try:
        new_customer = create_customer(
            db=db,
            name=customer.name,
            email=customer.email,
            phone=customer.phone
        )
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A customer with this email already exists."
        )

    return {
        "message": "Customer Registered Successfully",
        "customer_id": new_customer.customer_id,
        "name": new_customer.name,
        "email": new_customer.email
    }


@router.post("/register-customer-with-face")
async def register_customer_with_face(
    name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Register a customer with a face image.
    The image is saved to data/customers/{name}.jpg,
    the LBPH model is retrained, and the in-memory recognizer is reloaded.
    """

    # Save uploaded face image
    ext = os.path.splitext(file.filename)[1] if file.filename else ".jpg"
    if ext.lower() not in (".jpg", ".jpeg", ".png"):
        ext = ".jpg"

    image_filename = f"{name}{ext}"
    image_path = os.path.join(CUSTOMER_IMAGES_DIR, image_filename)

    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Register customer in DB with face_id
    try:
        new_customer = create_customer(
            db=db,
            name=name,
            email=email,
            phone=phone,
            face_id=name
        )
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A customer with this email already exists."
        )

    # Retrain the LBPH face recognition model
    train_result = train_model()

    # Reload the in-memory recognizer so it picks up the new face
    reload_model()

    return {
        "message": "Customer Registered with Face Successfully",
        "customer_id": new_customer.customer_id,
        "name": new_customer.name,
        "email": new_customer.email,
        "face_registered": True,
        "image_saved": image_filename,
        "training": train_result
    }