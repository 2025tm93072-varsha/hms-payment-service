import csv
from app.db.session import SessionLocal
from app.models.payment import Payment
from datetime import datetime

db = SessionLocal()

inserted = 0
skipped = 0

with open("hms_payments_indian.csv", newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)

    for row in reader:
        existing = db.query(Payment).filter(
            Payment.id == int(row["payment_id"])
        ).first()

        if existing:
            skipped += 1
            continue

        payment = Payment(
            id=int(row["payment_id"]),
            patient_id=int(row["bill_id"]),  # 🔥 map bill_id → patient_id
            amount=float(row["amount"]),
            status="SUCCESS",  # 🔥 since not in CSV
            idempotency_key=f"key_{row['payment_id']}",  # 🔥 generated
            created_at=datetime.fromisoformat(row["paid_at"])  # 🔥 map paid_at
        )

        db.add(payment)
        inserted += 1

db.commit()

print(f"Inserted: {inserted}")
print(f"Skipped: {skipped}")
print("Total:", db.query(Payment).count())

db.close()