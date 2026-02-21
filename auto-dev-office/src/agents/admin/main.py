"""
Administration Agent — FastAPI service (port 8000).
"""
from fastapi import FastAPI
from fastapi.responses import JSONResponse

from src.agents.admin.schemas import AdminRequest, AdminResponse
from src.agents.admin.logic import handle_admin_request

app = FastAPI(title="Auto-Dev Office — Administration Agent", version="1.0.0")


@app.get("/health")
async def health():
    return {"status": "ok", "agent": "administration", "role": "Office Manager"}


@app.post("/admin/request", response_model=AdminResponse)
async def admin_request(req: AdminRequest):
    try:
        result = handle_admin_request(req.goal)
        return AdminResponse(goal=req.goal, result=result)
    except Exception as e:
        return JSONResponse(status_code=500, content={"detail": str(e)})
