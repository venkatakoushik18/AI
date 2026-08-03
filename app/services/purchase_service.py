from sqlalchemy.orm import Session

from app.models.purchase import Purchase
from app.models.customer import Customer
from app.models.product import Product


def create_purchase(
    db: Session,
    customer_id: int,
    product_id: int
):
    purchase = Purchase(
        customer_id=customer_id,
        product_id=product_id
    )

    db.add(purchase)
    db.commit()
    db.refresh(purchase)

    return purchase


def get_purchase_history(
    db: Session,
    customer_id: int
):
    customer = (
        db.query(Customer)
        .filter(Customer.customer_id == customer_id)
        .first()
    )

    purchases = (
        db.query(Product)
        .join(
            Purchase,
            Product.product_id == Purchase.product_id
        )
        .filter(Purchase.customer_id == customer_id)
        .all()
    )

    return customer, purchases