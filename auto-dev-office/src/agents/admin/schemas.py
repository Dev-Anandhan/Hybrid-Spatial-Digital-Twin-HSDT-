"""
Administration Agent — Pydantic schemas.
"""
from pydantic import BaseModel
from typing import Optional


class AdminRequest(BaseModel):
    goal: str
    priority: Optional[str] = "medium"


class AdminResponse(BaseModel):
    goal: str
    result: str
    status: str = "completed"
