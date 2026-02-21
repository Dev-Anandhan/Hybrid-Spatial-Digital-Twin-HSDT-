"""
Email Service — MCP-style tool (port 8006).
Simulates sending emails (logs them in-memory).
"""
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import uuid

app = FastAPI(title="Email Service", version="1.0.0")

# In-memory sent log
sent_emails: list[dict] = []


class EmailRequest(BaseModel):
    to: str
    subject: str
    body: str


@app.get("/health")
async def health():
    return {"status": "ok", "service": "email_service", "port": 8006}


@app.post("/send")
async def send_email(request: EmailRequest):
    """Simulate sending an email."""
    record = {
        "email_id": str(uuid.uuid4())[:8],
        "to": request.to,
        "subject": request.subject,
        "body": request.body,
        "status": "sent",
        "timestamp": datetime.utcnow().isoformat(),
    }
    sent_emails.append(record)
    print(f"[EMAIL] To: {request.to} | Subject: {request.subject}")
    return {"message": f"Email sent to {request.to}", "email": record}


@app.get("/sent")
async def list_sent():
    return {"emails": sent_emails, "count": len(sent_emails)}
