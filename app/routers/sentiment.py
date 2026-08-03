from fastapi import APIRouter
from pydantic import BaseModel

from app.services.sentiment_service import analyze_sentiment

router = APIRouter()


class Review(BaseModel):
    text: str


@router.post("/analyze-sentiment")
def sentiment(review: Review):

    result = analyze_sentiment(review.text)

    return result