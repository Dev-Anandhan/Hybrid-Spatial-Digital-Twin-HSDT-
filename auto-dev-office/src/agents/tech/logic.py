"""
Technical Agent — Role: "Senior Engineer"
Uses LangChain agent with tool calling + RAG context.
Handles code generation, testing, deployment, documentation.
"""
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from dotenv import load_dotenv
import os

from src.agents.shared.tools import tech_tools
from src.agents.shared.rag import get_rag_response

load_dotenv()

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp")

# ---------------------------------------------------------------------------
# LLM
# ---------------------------------------------------------------------------
llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.2,
)

# ---------------------------------------------------------------------------
# Prompt — proper ChatPromptTemplate for create_tool_calling_agent
# ---------------------------------------------------------------------------
system_message = (
    "You are the Technical Agent (role: Senior Engineer) for Auto-Dev Office.\n"
    "Your responsibilities:\n"
    "- Write production-quality code based on specifications.\n"
    "- Run tests and fix failing tests.\n"
    "- Deploy services to staging and production environments.\n"
    "- Generate technical documentation.\n"
    "- Use RAG to ground decisions in codebase context and tickets.\n"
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
agent = create_tool_calling_agent(llm, tech_tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tech_tools, verbose=True)


def handle_tech_request(spec: str) -> str:
    """Process a technical/engineering request."""
    # Optionally enrich with RAG context
    context = ""
    try:
        context = get_rag_response(spec)
    except Exception:
        context = "(no RAG context available)"

    enriched_input = (
        f"RAG context from codebase/tickets:\n{context}\n\n"
        f"User request: {spec}"
    )
    result = agent_executor.invoke({"input": enriched_input})
    return result["output"]
