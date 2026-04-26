from pydantic import BaseModel

class PaymentRequest(BaseModel):
    patient_id: int
    amount: float
    idempotency_key: str