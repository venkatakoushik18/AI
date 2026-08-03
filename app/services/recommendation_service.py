from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.models.product import Product
from app.models.purchase import Purchase


def recommend_products(db: Session, customer_id: int):

    customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    if not customer:
        return None

    purchased = db.query(Purchase.product_id).filter(
        Purchase.customer_id == customer_id
    ).all()

    purchased_ids = [p.product_id for p in purchased]

    recommendations = db.query(Product).filter(
        ~Product.product_id.in_(purchased_ids)
    ).limit(3).all()

    return {
        "customer": customer.name,
        "recommendations": [
            product.product_name
            for product in recommendations
        ]
    }