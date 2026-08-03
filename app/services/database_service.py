from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.customer import Customer


def get_customer_by_name(name: str):

    db: Session = SessionLocal()

    customer = (
        db.query(Customer)
        .filter(Customer.name == name)
        .first()
    )

    db.close()

    return customer