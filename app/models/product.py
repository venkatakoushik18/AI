from sqlalchemy import Column, Integer, String, DECIMAL, TIMESTAMP
from sqlalchemy.sql import func

from app.database import Base


class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String(100))
    category = Column(String(50))
    confidence = Column(DECIMAL(5, 2))
    price = Column(DECIMAL(10, 2))
    created_at = Column(TIMESTAMP, server_default=func.now())