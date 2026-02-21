"""
Code Service — MCP-style tool (port 8003).
Code generation using Gemini (free tier).
"""
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from dotenv import load_dotenv
import google.generativeai as genai
import os

load_dotenv()

app = FastAPI(title="Code Service", version="1.0.0")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp")

if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)


class CodeRequest(BaseModel):
    spec: str
    language: Optional[str] = "python"


@app.get("/health")
async def health():
    return {"status": "ok", "service": "code_service", "port": 8003}


@app.post("/generate")
async def generate_code(request: CodeRequest):
    """Generate code from a natural-language specification using Gemini."""
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        prompt = (
            f"You are a senior software engineer. Generate clean, production-ready "
            f"{request.language} code for the following specification:\n\n"
            f"{request.spec}\n\n"
            f"Return only the code with comments. No markdown fences."
        )
        response = model.generate_content(prompt)
        return {
            "spec": request.spec,
            "language": request.language,
            "code": response.text,
        }
    except Exception as e:
        return {"error": str(e)}
