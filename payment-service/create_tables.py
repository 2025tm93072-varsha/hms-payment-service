from app.db.session import engine, Base
from app.models.payment import Payment

Base.metadata.create_all(bind=engine)

print("Payment tables created")