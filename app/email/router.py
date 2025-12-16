from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def email_message():
    return {"message": "Welcome to Gemini AutoCompose Email! Use the /email endpoint to generate an email."}
    