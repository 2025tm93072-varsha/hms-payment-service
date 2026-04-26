def process_payment(db, data):
    existing = db.query(Payment).filter(
        Payment.idempotency_key == data.idempotency_key
    ).first()

    if existing:
        return existing  # 🔥 idempotency

    payment = Payment(
        patient_id=data.patient_id,
        amount=data.amount,
        status="SUCCESS",
        idempotency_key=data.idempotency_key
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment