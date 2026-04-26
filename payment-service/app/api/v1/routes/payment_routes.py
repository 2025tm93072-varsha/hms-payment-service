from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.services.payment_service import process_payment
from app.api.v1.schemas.payment_schema import PaymentRequest

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def pay(data: PaymentRequest, db: Session = Depends(get_db)):
    return process_payment(db, data)