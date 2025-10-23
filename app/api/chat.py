# app/api/chat.py
from fastapi import APIRouter
from openai import OpenAI
from app.core.config import OPENAI_API_KEY

router = APIRouter()

client = OpenAI(api_key=OPENAI_API_KEY)

@router.get("/test")
async def test_chat():
    return {"status": "Chat endpoint working!"}
