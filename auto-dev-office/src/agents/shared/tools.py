"""
LangChain StructuredTool wrappers for all MCP-style tool services.
Each tool calls a local FastAPI service via HTTP.
"""
from langchain.tools import StructuredTool
import requests


# ---------------------------------------------------------------------------
# Helper — safe POST to a tool service
# ---------------------------------------------------------------------------
def _post(url: str, payload: dict) -> str:
    try:
        resp = requests.post(url, json=payload, timeout=30)
        resp.raise_for_status()
        return str(resp.json())
    except Exception as e:
        return f"Tool call failed: {e}"


# ---------------------------------------------------------------------------
# 1. Ticket Service (port 8002)
# ---------------------------------------------------------------------------
def create_ticket(title: str, description: str) -> str:
    """Create a project ticket with a title and description."""
    return _post("http://localhost:8002/tickets", {"title": title, "description": description})


def list_tickets() -> str:
    """List all existing tickets."""
    try:
        resp = requests.get("http://localhost:8002/tickets", timeout=10)
        return str(resp.json())
    except Exception as e:
        return f"Tool call failed: {e}"


# ---------------------------------------------------------------------------
# 2. Code Service (port 8003)
# ---------------------------------------------------------------------------
def generate_code(spec: str, language: str = "python") -> str:
    """Generate code from a natural-language specification."""
    return _post("http://localhost:8003/generate", {"spec": spec, "language": language})


# ---------------------------------------------------------------------------
# 3. Test Service (port 8004)
# ---------------------------------------------------------------------------
def run_tests(service: str) -> str:
    """Run tests for a given service / module name."""
    return _post("http://localhost:8004/tests", {"service": service})


# ---------------------------------------------------------------------------
# 4. Deploy Service (port 8005)
# ---------------------------------------------------------------------------
def deploy_service(service: str, environment: str = "staging") -> str:
    """Deploy a service to an environment (staging / production)."""
    return _post("http://localhost:8005/deploy", {"service": service, "environment": environment})


# ---------------------------------------------------------------------------
# 5. Email Service (port 8006)
# ---------------------------------------------------------------------------
def send_email(to: str, subject: str, body: str) -> str:
    """Send an email to a recipient."""
    return _post("http://localhost:8006/send", {"to": to, "subject": subject, "body": body})


# ---------------------------------------------------------------------------
# 6. Slack Service (port 8007)
# ---------------------------------------------------------------------------
def send_slack_message(channel: str, message: str) -> str:
    """Send a Slack message to a channel."""
    return _post("http://localhost:8007/send", {"channel": channel, "message": message})


# ---------------------------------------------------------------------------
# Wrap as LangChain StructuredTool objects
# ---------------------------------------------------------------------------
ticket_tool = StructuredTool.from_function(
    func=create_ticket,
    name="create_ticket",
    description="Create a project ticket with title and description",
)

list_tickets_tool = StructuredTool.from_function(
    func=list_tickets,
    name="list_tickets",
    description="List all existing project tickets",
)

code_tool = StructuredTool.from_function(
    func=generate_code,
    name="generate_code",
    description="Generate code from a natural-language specification",
)

test_tool = StructuredTool.from_function(
    func=run_tests,
    name="run_tests",
    description="Run tests for a given service or module",
)

deploy_tool = StructuredTool.from_function(
    func=deploy_service,
    name="deploy_service",
    description="Deploy a service to staging or production",
)

email_tool = StructuredTool.from_function(
    func=send_email,
    name="send_email",
    description="Send an email to a recipient",
)

slack_tool = StructuredTool.from_function(
    func=send_slack_message,
    name="send_slack_message",
    description="Send a Slack message to a channel",
)


# Admin tools: ticket, email, slack
admin_tools = [ticket_tool, list_tickets_tool, email_tool, slack_tool]

# Tech tools: code, test, deploy
tech_tools = [code_tool, test_tool, deploy_tool]

# All tools combined
all_tools = admin_tools + tech_tools
