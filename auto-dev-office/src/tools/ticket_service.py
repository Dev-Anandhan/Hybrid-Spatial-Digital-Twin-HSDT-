"""
Ticket Service — MCP-style tool (port 8002).
CRUD operations for project tickets.
"""
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uuid

app = FastAPI(title="Ticket Service", version="1.0.0")

# In-memory ticket store (swap for a real DB in production)
tickets: dict[str, dict] = {}


class TicketCreate(BaseModel):
    title: str
    description: str
    priority: Optional[str] = "medium"
    assignee: Optional[str] = None


class TicketUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    assignee: Optional[str] = None


@app.get("/health")
async def health():
    return {"status": "ok", "service": "ticket_service", "port": 8002}


@app.post("/tickets")
async def create_ticket(ticket: TicketCreate):
    ticket_id = str(uuid.uuid4())[:8]
    record = {
        "id": ticket_id,
        "title": ticket.title,
        "description": ticket.description,
        "priority": ticket.priority,
        "assignee": ticket.assignee,
        "status": "open",
        "created_at": datetime.utcnow().isoformat(),
    }
    tickets[ticket_id] = record
    return {"message": "Ticket created", "ticket": record}


@app.get("/tickets")
async def list_tickets():
    return {"tickets": list(tickets.values()), "count": len(tickets)}


@app.get("/tickets/{ticket_id}")
async def get_ticket(ticket_id: str):
    if ticket_id not in tickets:
        return {"error": f"Ticket {ticket_id} not found"}
    return tickets[ticket_id]


@app.put("/tickets/{ticket_id}")
async def update_ticket(ticket_id: str, update: TicketUpdate):
    if ticket_id not in tickets:
        return {"error": f"Ticket {ticket_id} not found"}
    for field, value in update.model_dump(exclude_none=True).items():
        tickets[ticket_id][field] = value
    return {"message": "Ticket updated", "ticket": tickets[ticket_id]}
