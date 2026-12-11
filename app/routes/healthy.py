from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.db.database import get_db
from sqlalchemy.exc import SQLAlchemyError


router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/")
def health_check():
    return {"message": "backend is healthy"}


@router.get("/database")
def database_health(db: Annotated[Session, Depends(get_db)]):
    try:
        db.execute(text("SELECT 1"))
        
        return {"status": "healthy", "message": "Database is connected"}
    except SQLAlchemyError as exc:
        raise HTTPException(
            detail="databse connection failed",
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        ) from exc
