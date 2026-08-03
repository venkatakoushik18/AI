from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.database import Base


class Review(Base):
    __tablename__ = "reviews"

    review_id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(
        Integer,
        ForeignKey("customers.customer_id")
    )
    product_id = Column(
        Integer,
        ForeignKey("products.product_id")
    )
    review_text = Column(Text)
    sentiment = Column(String(50))