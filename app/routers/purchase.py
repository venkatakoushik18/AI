from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.purchase_service import (
    create_purchase,
    get_purchase_history
)

router = APIRouter()


class PurchaseRequest(BaseModel):
    customer_id: int
    product_id: int





@router.post("/purchase")
def purchase_product(
    purchase: PurchaseRequest,
    db: Session = Depends(get_db)
):

    new_purchase = create_purchase(
        db=db,
        customer_id=purchase.customer_id,
        product_id=purchase.product_id
    )

    return {
        "message": "Purchase Saved Successfully",
        "purchase_id": new_purchase.purchase_id
    }


@router.get("/purchase-history/{customer_id}")
def purchase_history(
    customer_id: int,
    db: Session = Depends(get_db)
):

    customer, purchases = get_purchase_history(
        db,
        customer_id
    )

    if customer is None:
        return {
            "message": "Customer Not Found"
        }

    return {
        "customer": customer.name,
        "purchases": [
            {
                "product": product.product_name,
                "category": product.category,
                "price": float(product.price)
            }
            for product in purchases
        ]
    }