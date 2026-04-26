from fastapi import FastAPI
from app.api.v1.routes import payment_routes

app = FastAPI(title="Payment Service", version="1.0.0")

app.include_router(payment_routes.router, prefix="/v1/payments", tags=["Payments"])

@app.get("/health")
def health_check():
    return {"status": "UP"}