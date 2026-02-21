"""
Technical Agent — FastAPI service (port 8001).
"""
from fastapi import FastAPI
from fastapi.responses import JSONResponse

from src.agents.tech.schemas import TechRequest, TechResponse
from src.agents.tech.logic import handle_tech_request

app = FastAPI(title="Auto-Dev Office — Technical Agent", version="1.0.0")


@app.get("/health")
async def health():
    return {"status": "ok", "agent": "technical", "role": "Senior Engineer"}


@app.post("/tech/request", response_model=TechResponse)
async def tech_request(req: TechRequest):
    try:
        result = handle_tech_request(req.spec)
        return TechResponse(spec=req.spec, result=result)
    except Exception as e:
        return JSONResponse(status_code=500, content={"detail": str(e)})
