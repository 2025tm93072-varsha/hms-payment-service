from app.models.payment import Payment

def process_payment(db, data):
    existing = db.query(Payment).filter(
        Payment.idempotency_key == data.idempotency_key
    ).first()

    if existing:
        return existing

    payment = Payment(
        patient_id=data.patient_id,
        amount=data.amount,
        status="SUCCESS",
        idempotency_key=data.idempotency_key
        # ❌ DO NOT pass created_at manually
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment