from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.security import verify_api_key
from fastapi import Security

from app.database import get_db

from app.services.dashboard_service import get_dashboard_stats

router = APIRouter()





@router.get("/dashboard/stats")
def dashboard_stats(
    db: Session = Depends(get_db),
    api_key: str = Security(verify_api_key)
):

    return get_dashboard_stats(db)