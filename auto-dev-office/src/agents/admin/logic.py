"""
Administration Agent — Role: "Office Manager"
Uses LangChain agent with tool calling + RAG context.
Handles planning, budgeting, hiring, risk assessment, client communication.
"""
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from dotenv import load_dotenv
import os

from src.agents.shared.tools import admin_tools
from src.agents.shared.rag import get_rag_response

load_dotenv()

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp")

# ---------------------------------------------------------------------------
# LLM
# ---------------------------------------------------------------------------
llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.3,
)

# ---------------------------------------------------------------------------
# Prompt — proper ChatPromptTemplate for create_tool_calling_agent
# ---------------------------------------------------------------------------
system_message = (
    "You are the Administration Agent (role: Office Manager) for Auto-Dev Office.\n"
    "Your responsibilities:\n"
    "- Plan projects, break them into tasks, and create tickets.\n"
    "- Communicate with stakeholders via email and Slack.\n"
    "- Handle budgeting, hiring, and risk assessment.\n"
    "- Use RAG to ground decisions in internal company docs and policies.\n"
    "- Always use your tools to take concrete actions.\n"
)

prompt = ChatPromptTemplate.from_messages([
    ("system", system_message),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

# ---------------------------------------------------------------------------
# Agent
# ---------------------------------------------------------------------------
agent = create_tool_calling_agent(llm, admin_tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=admin_tools, verbose=True)


def handle_admin_request(goal: str) -> str:
    """Process an admin/office-management request."""
    # Optionally enrich with RAG context
    context = ""
    try:
        context = get_rag_response(goal)
    except Exception:
        context = "(no RAG context available)"

    enriched_input = (
        f"RAG context from company docs:\n{context}\n\n"
        f"User request: {goal}"
    )
    result = agent_executor.invoke({"input": enriched_input})
    return result["output"]
