"""
Tests for MCP-style tool services.
"""
import pytest
from fastapi.testclient import TestClient


# ---------------------------------------------------------------------------
# Ticket Service
# ---------------------------------------------------------------------------
def test_ticket_service_health():
    from src.tools.ticket_service import app
    client = TestClient(app)
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["service"] == "ticket_service"


def test_create_and_list_tickets():
    from src.tools.ticket_service import app
    client = TestClient(app)

    # Create
    resp = client.post("/tickets", json={"title": "Bug fix", "description": "Fix login bug"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["ticket"]["title"] == "Bug fix"

    # List
    resp = client.get("/tickets")
    assert resp.status_code == 200
    assert resp.json()["count"] >= 1


# ---------------------------------------------------------------------------
# Test Service
# ---------------------------------------------------------------------------
def test_test_service_health():
    from src.tools.test_service import app
    client = TestClient(app)
    resp = client.get("/health")
    assert resp.status_code == 200


def test_run_tests():
    from src.tools.test_service import app
    client = TestClient(app)
    resp = client.post("/tests", json={"service": "auth"})
    assert resp.status_code == 200
    data = resp.json()
    assert "total_tests" in data
    assert "passed" in data


# ---------------------------------------------------------------------------
# Deploy Service
# ---------------------------------------------------------------------------
def test_deploy_service_health():
    from src.tools.deploy_service import app
    client = TestClient(app)
    resp = client.get("/health")
    assert resp.status_code == 200


def test_deploy():
    from src.tools.deploy_service import app
    client = TestClient(app)
    resp = client.post("/deploy", json={"service": "auth", "environment": "staging"})
    assert resp.status_code == 200
    assert "deployed" in resp.json()["deployment"]["status"]


# ---------------------------------------------------------------------------
# Email Service
# ---------------------------------------------------------------------------
def test_email_service_health():
    from src.tools.email_service import app
    client = TestClient(app)
    resp = client.get("/health")
    assert resp.status_code == 200


def test_send_email():
    from src.tools.email_service import app
    client = TestClient(app)
    resp = client.post("/send", json={
        "to": "dev@example.com",
        "subject": "Test",
        "body": "Hello"
    })
    assert resp.status_code == 200
    assert resp.json()["email"]["status"] == "sent"


# ---------------------------------------------------------------------------
# Slack Service
# ---------------------------------------------------------------------------
def test_slack_service_health():
    from src.tools.slack_service import app
    client = TestClient(app)
    resp = client.get("/health")
    assert resp.status_code == 200


def test_send_slack():
    from src.tools.slack_service import app
    client = TestClient(app)
    resp = client.post("/send", json={"channel": "general", "message": "Hello team!"})
    assert resp.status_code == 200
    assert resp.json()["record"]["status"] == "delivered"
