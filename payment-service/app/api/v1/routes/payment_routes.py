from fastapi import APIRouter

router = APIRouter()

@router.post("/")
def test():
    return {"message": "Payment working"}