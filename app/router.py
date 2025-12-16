from fastapi import APIRouter
from app.email.model import EmailRequest
from app.graph import generate_email_graph

router = APIRouter()

@router.post("/generate_email")
async def generate_email(request: EmailRequest):
    graph = generate_email_graph(request.ai_model, request.tone, request.language, request.context)
    response = graph.invoke({})
    return response