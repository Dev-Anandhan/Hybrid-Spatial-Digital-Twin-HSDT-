"""
Tests for Technical Agent.
"""
import pytest
from unittest.mock import patch, MagicMock


def test_tech_logic_importable():
    """Verify tech logic module is importable."""
    from src.agents.tech.logic import handle_tech_request
    assert callable(handle_tech_request)


@patch("src.agents.tech.logic.agent_executor")
@patch("src.agents.tech.logic.get_rag_response")
def test_handle_tech_request(mock_rag, mock_executor):
    """Verify handle_tech_request returns a string result."""
    mock_rag.return_value = "code context"
    mock_executor.invoke.return_value = {"output": "Code generated successfully"}

    from src.agents.tech.logic import handle_tech_request
    result = handle_tech_request("Build a REST API")
    assert isinstance(result, str)


def test_tech_schemas():
    """Verify tech schemas are valid."""
    from src.agents.tech.schemas import TechRequest, TechResponse

    req = TechRequest(spec="Build a REST API")
    assert req.spec == "Build a REST API"
    assert req.language == "python"

    resp = TechResponse(spec="test", result="done")
    assert resp.status == "completed"
