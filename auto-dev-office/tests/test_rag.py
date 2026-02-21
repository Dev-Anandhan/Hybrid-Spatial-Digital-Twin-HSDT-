"""
Tests for RAG pipeline (LangChain + Qdrant + Gemini).
"""
import pytest
from unittest.mock import patch, MagicMock


def test_rag_chain_exists():
    """Verify rag_chain is importable and callable."""
    from src.agents.shared.rag import rag_chain
    assert rag_chain is not None


def test_get_rag_response_function_exists():
    """Verify get_rag_response function exists."""
    from src.agents.shared.rag import get_rag_response
    assert callable(get_rag_response)


@patch("src.agents.shared.rag.rag_chain")
def test_get_rag_response_returns_string(mock_chain):
    """Verify get_rag_response returns a string."""
    mock_chain.invoke.return_value = "Test answer"
    from src.agents.shared.rag import get_rag_response
    # Re-mock after import
    with patch("src.agents.shared.rag.rag_chain") as mock:
        mock.invoke.return_value = "Test answer"
        result = get_rag_response("What is the project?")
        assert isinstance(result, str)
