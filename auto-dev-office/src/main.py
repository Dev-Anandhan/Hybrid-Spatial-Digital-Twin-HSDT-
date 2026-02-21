"""
Auto-Dev Office — Main FastAPI Application.
Endpoints:
  POST /query   — RAG query (LangChain + Qdrant + Gemini)
  POST /mistral — Proxy to Mistral API (free tier)
  GET  /health  — Health check
"""
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import requests
from dotenv import load_dotenv
import os

from src.agents.shared.rag import get_rag_response

load_dotenv()

app = FastAPI(
    title="Auto-Dev Office",
    description="AI-Driven Autonomous Software Office",
    version="1.0.0",
)

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
MISTRAL_BASE_URL = os.getenv("MISTRAL_BASE_URL", "https://api.mistral.ai/v1")


# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------
class QueryRequest(BaseModel):
    question: str


class MistralRequest(BaseModel):
    prompt: str
    model: str = "mistral-small"


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------
@app.get("/health")
async def health():
    return {"status": "ok", "service": "auto-dev-office-main"}


@app.post("/query")
async def query_rag(request: QueryRequest):
    """RAG query — retrieves context from Qdrant, generates answer with Gemini."""
    try:
        answer = get_rag_response(request.question)
        return {"question": request.question, "answer": answer}
    except Exception as e:
        return JSONResponse(status_code=500, content={"detail": str(e)})


@app.post("/mistral")
async def mistral_proxy(request: MistralRequest):
    """Proxy to Mistral API for code generation, testing, deployment, docs."""
    headers = {
        "Authorization": f"Bearer {MISTRAL_API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "model": request.model,
        "messages": [{"role": "user", "content": request.prompt}],
    }
    try:
        resp = requests.post(
            f"{MISTRAL_BASE_URL}/chat/completions",
            json=data,
            headers=headers,
            timeout=60,
        )
        return resp.json()
    except Exception as e:
        return JSONResponse(status_code=502, content={"detail": str(e)})
