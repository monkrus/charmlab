# app/main.py
from fastapi import FastAPI
from app.api import chat, expenses
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Charmlab API")

# Allow local dev or future frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or restrict later to your domain(s)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Routers
app.include_router(chat.router, prefix="/api/v1/chat", tags=["Chat"])
app.include_router(expenses.router, prefix="/api/v1/expenses", tags=["Expenses"])

@app.get("/")
async def root():
    return {"message": "Welcome to Charmlab API"}
