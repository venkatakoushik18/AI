from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.recommendation_service import recommend_products

router = APIRouter()


@router.get("/recommend-products/{customer_id}")
def get_recommendations(
    customer_id: int,
    db: Session = Depends(get_db)
):

    result = recommend_products(db, customer_id)

    if result is None:
        return {
            "message": "Customer not found"
        }

    return result