from sqlalchemy.orm import Session

from app.models.review import Review


def create_review(
    db: Session,
    customer_id: int,
    product_id: int,
    review_text: str,
    sentiment: str
):
    review = Review(
        customer_id=customer_id,
        product_id=product_id,
        review_text=review_text,
        sentiment=sentiment
    )

    db.add(review)
    db.commit()
    db.refresh(review)

    return review


def get_reviews(db: Session):
    return db.query(Review).all()