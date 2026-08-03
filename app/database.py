import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

MYSQL_URL = os.getenv("DATABASE_URL", "mysql+pymysql://root:Pogo1234@localhost/smart_retail_ai")

try:
    engine = create_engine(MYSQL_URL, pool_pre_ping=True)
    with engine.connect() as conn:
        pass
    print("[OK] Connected to MySQL Database")
except Exception as e:
    print(f"[!] Could not connect to MySQL Database: {e}")
    print("[!] Falling back to SQLite database (smart_retail_ai.db)...")
    SQLITE_URL = "sqlite:///./smart_retail_ai.db"
    engine = create_engine(SQLITE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

from app.models.customer import Customer
from app.models.product import Product
from app.models.purchase import Purchase
from app.models.review import Review

Base.metadata.create_all(bind=engine)


def get_db():
    """Shared database session dependency for FastAPI routers."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
