"""
Test Service — MCP-style tool (port 8004).
Simulates running tests for a given service/module.
"""
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import random

app = FastAPI(title="Test Service", version="1.0.0")


class TestRequest(BaseModel):
    service: str


@app.get("/health")
async def health():
    return {"status": "ok", "service": "test_service", "port": 8004}


@app.post("/tests")
async def run_tests(request: TestRequest):
    """Simulate running a test suite for a service."""
    total = random.randint(5, 20)
    passed = random.randint(int(total * 0.7), total)
    failed = total - passed

    return {
        "service": request.service,
        "total_tests": total,
        "passed": passed,
        "failed": failed,
        "coverage": f"{random.randint(70, 98)}%",
        "duration_ms": random.randint(200, 5000),
        "status": "pass" if failed == 0 else "fail",
        "timestamp": datetime.utcnow().isoformat(),
    }
