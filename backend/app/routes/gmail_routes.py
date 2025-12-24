from fastapi import APIRouter
from ..services.gmail_service import get_gmail_summary

router = APIRouter(
    prefix="/gmail",
    tags=["Gmail"]
)

@router.get("/summary")
def gmail_summary():
    return get_gmail_summary()
