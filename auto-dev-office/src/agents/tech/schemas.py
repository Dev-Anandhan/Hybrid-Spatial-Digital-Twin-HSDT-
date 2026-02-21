"""
Technical Agent — Pydantic schemas.
"""
from pydantic import BaseModel
from typing import Optional


class TechRequest(BaseModel):
    spec: str
    language: Optional[str] = "python"


class TechResponse(BaseModel):
    spec: str
    result: str
    status: str = "completed"
