from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db

from app.services.review_service import (
    create_review,
    get_reviews
)

from app.services.sentiment_service import analyze_sentiment

router = APIRouter()


class ReviewRequest(BaseModel):
    customer_id: int
    product_id: int
    review_text: str


# ----------------------------
# Add Review
# ----------------------------
@router.post("/review")
def add_review(
    review: ReviewRequest,
    db: Session = Depends(get_db)
):

    result = analyze_sentiment(review.review_text)

    new_review = create_review(
        db=db,
        customer_id=review.customer_id,
        product_id=review.product_id,
        review_text=review.review_text,
        sentiment=result["sentiment"]
    )

    return {
        "message": "Review Added Successfully",
        "review_id": new_review.review_id,
        "sentiment": result["sentiment"],
        "confidence": result["confidence"]
    }


# ----------------------------
# Get All Reviews
# ----------------------------
@router.get("/reviews")
def all_reviews(
    db: Session = Depends(get_db)
):

    reviews = get_reviews(db)

    return [
        {
            "review_id": review.review_id,
            "customer_id": review.customer_id,
            "product_id": review.product_id,
            "review": review.review_text,
            "sentiment": review.sentiment
        }
        for review in reviews
    ]