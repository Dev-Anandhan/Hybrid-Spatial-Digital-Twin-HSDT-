"""
Slack Service — MCP-style tool (port 8007).
Simulates sending Slack messages (logs them in-memory).
"""
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import uuid

app = FastAPI(title="Slack Service", version="1.0.0")

# In-memory message log
messages: list[dict] = []


class SlackRequest(BaseModel):
    channel: str
    message: str


@app.get("/health")
async def health():
    return {"status": "ok", "service": "slack_service", "port": 8007}


@app.post("/send")
async def send_message(request: SlackRequest):
    """Simulate sending a Slack message."""
    record = {
        "message_id": str(uuid.uuid4())[:8],
        "channel": request.channel,
        "message": request.message,
        "status": "delivered",
        "timestamp": datetime.utcnow().isoformat(),
    }
    messages.append(record)
    print(f"[SLACK] #{request.channel}: {request.message}")
    return {"message": f"Message sent to #{request.channel}", "record": record}


@app.get("/messages")
async def list_messages():
    return {"messages": messages, "count": len(messages)}
