from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def chat_message():
    return {"message": "Welcome to Gemini AutoCompose Chat! Use the /chat endpoint to start a conversation."}