from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.customer import Customer
from app.models.product import Product
from app.models.purchase import Purchase
from app.models.review import Review


def get_dashboard_stats(db: Session):

    total_customers = db.query(Customer).count()

    total_products = db.query(Product).count()

    total_purchases = db.query(Purchase).count()

    total_reviews = db.query(Review).count()

    positive_reviews = (
        db.query(Review)
        .filter(Review.sentiment == "Positive")
        .count()
    )

    negative_reviews = (
        db.query(Review)
        .filter(Review.sentiment == "Negative")
        .count()
    )

    neutral_reviews = (
        db.query(Review)
        .filter(Review.sentiment == "Neutral")
        .count()
    )

    return {
        "total_customers": total_customers,
        "total_products": total_products,
        "total_purchases": total_purchases,
        "total_reviews": total_reviews,
        "positive_reviews": positive_reviews,
        "negative_reviews": negative_reviews,
        "neutral_reviews": neutral_reviews
    }