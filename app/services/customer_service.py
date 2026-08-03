from sqlalchemy.orm import Session

from app.models.customer import Customer


def create_customer(
    db: Session,
    name: str,
    email: str,
    phone: str,
    face_id: str = None
):
    customer = Customer(
        name=name,
        email=email,
        phone=phone,
        face_id=face_id
    )

    db.add(customer)
    db.commit()
    db.refresh(customer)

    return customer