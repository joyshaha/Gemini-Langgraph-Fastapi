from fastapi import FastAPI
from dotenv import load_dotenv
import google.generativeai as genai
import os
import uvicorn

from app.router import router as api_router
from app.email.router import router as email_router
from app.chat.router import router as chat_router

load_dotenv()
app = FastAPI()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

@app.get("/")
def read_root():
    return {"message": "Hello, Gemini LangGraph FastAPI Backend is live!"}

app.include_router(api_router, prefix="/api")
app.include_router(email_router, prefix="/email")
app.include_router(chat_router, prefix="/chat")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
    # to run the app, run the command: uvicorn main:app --reload
