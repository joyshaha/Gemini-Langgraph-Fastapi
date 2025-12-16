import google.generativeai as genai
from fastapi import HTTPException

def generate_email_gemini(language: str, tone: str, context: str):
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")

        prompt = f"""
        Generate an email in {language} with a {tone} tone. Context: {context}
        Return the response in this format:
        Subject: //subject
        Body: //body
        """

        response = model.generate_content(prompt)
        response_text = response.text.strip()

        subject, body = response_text.split("Body:", 1) if "Body:" in response_text else ("No Subject", response_text)
        subject = subject.replace("Subject:", "").strip()
        body = body.strip()

        return {"subject": subject, "body": body}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))