from pydantic import BaseModel

class EmailRequest(BaseModel):
    tone: str      
    ai_model: str  
    language: str  
    context: str  