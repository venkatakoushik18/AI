import app.pipeline
from fastapi import FastAPI

from app.routers.product import router as product_router
from app.routers.sentiment import router as sentiment_router
from app.routers.chatbot import router as chatbot_router
from app.routers.customer import router as customer_router
from app.routers.face import router as face_router
from app.routers.recommendation import router as recommendation_router
from app.routers.purchase import router as purchase_router
from app.routers.review import router as review_router
from app.routers.dashboard import router as dashboard_router


app = FastAPI(
    title="Smart Retail AI",
    version="1.0"
)

app.include_router(product_router)
app.include_router(sentiment_router)
app.include_router(chatbot_router)
app.include_router(customer_router)
app.include_router(face_router)
app.include_router(recommendation_router)
app.include_router(purchase_router)
app.include_router(review_router)
app.include_router(dashboard_router)


@app.get("/")
def home():
    return {
        "message": "Smart Retail AI API is Running"
    }