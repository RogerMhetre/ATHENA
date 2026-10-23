import os

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai

load_dotenv()

router = APIRouter(prefix="/mentor", tags=["AI Cyber Mentor"])

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is not configured.")

client = genai.Client(api_key=api_key)


class MentorRequest(BaseModel):
    message: str


class MentorResponse(BaseModel):
    response: str


@router.post("/chat", response_model=MentorResponse)
def chat_with_mentor(request: MentorRequest):
    try:
        prompt = f"""
You are ATHENA, an AI Cybersecurity Mentor inside a cybersecurity
learning and simulation game.

Your job is to teach cybersecurity concepts clearly to beginners.

Rules:
- Be educational and practical.
- Explain concepts in simple language.
- Help the learner understand defensive cybersecurity.
- For potentially harmful requests, provide safe defensive explanations
  instead of instructions for real-world abuse.
- Keep responses reasonably concise.

Student question:
{request.message}
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return MentorResponse(response=response.text)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Gemini request failed: {str(e)}"
        )