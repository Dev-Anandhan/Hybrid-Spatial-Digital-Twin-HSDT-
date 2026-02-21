"""
Tests for Administration Agent.
"""
import pytest
from unittest.mock import patch, MagicMock


def test_admin_logic_importable():
    """Verify admin logic module is importable."""
    from src.agents.admin.logic import handle_admin_request
    assert callable(handle_admin_request)


@patch("src.agents.admin.logic.agent_executor")
@patch("src.agents.admin.logic.get_rag_response")
def test_handle_admin_request(mock_rag, mock_executor):
    """Verify handle_admin_request returns a string result."""
    mock_rag.return_value = "context"
    mock_executor.invoke.return_value = {"output": "Project planned successfully"}

    from src.agents.admin.logic import handle_admin_request
    result = handle_admin_request("Plan a new feature")
    assert isinstance(result, str)


def test_admin_schemas():
    """Verify admin schemas are valid."""
    from src.agents.admin.schemas import AdminRequest, AdminResponse

    req = AdminRequest(goal="test goal")
    assert req.goal == "test goal"
    assert req.priority == "medium"

    resp = AdminResponse(goal="test", result="done")
    assert resp.status == "completed"
