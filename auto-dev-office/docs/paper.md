# Auto-Dev Office — IEEE-Style Project Report

## Abstract

Auto-Dev Office is an AI-driven system for autonomous software offices. It uses
role-based LLM agents (Administration Agent and Technical Agent) that leverage
Retrieval-Augmented Generation (RAG) over internal documents, tickets, and code
to make grounded decisions. The system exposes MCP-style tool services for
real-world actions (ticketing, code generation, testing, deployment, communication)
and integrates both Gemini (free tier) and Mistral APIs for reasoning and code tasks.

## 1. Introduction

### 1.1 Motivation
Software offices in emerging tech hubs face resource constraints. An autonomous,
AI-supervised office system can handle routine planning, coding, testing, and
deployment tasks — freeing human engineers for high-value work.

### 1.2 Goal
Build a modular, extensible foundation for an autonomous software office with:
- Role-based AI agents (Office Manager, Senior Engineer)
- RAG-grounded decision making
- MCP-style tool integration
- Free-tier LLM usage (Gemini + Mistral)

## 2. Related Work
- **AutoDev** (Microsoft) — autonomous IDE agent
- **Devin** (Cognition) — AI software engineer
- **LangChain Agents** — tool-calling LLM agents
- **MCP (Model Context Protocol)** — structured tool services

## 3. Architecture

```
┌──────────────┐     ┌──────────────┐
│  Admin Agent │     │  Tech Agent  │
│ (Office Mgr) │     │ (Sr Engineer)│
└──────┬───────┘     └──────┬───────┘
       │                     │
       ▼                     ▼
┌─────────────────────────────────────┐
│         Shared RAG Pipeline         │
│  (Qdrant + HuggingFace + Gemini)   │
└─────────────────────────────────────┘
       │                     │
       ▼                     ▼
┌────────────────────────────────────────────────────┐
│              MCP-Style Tool Services               │
│  Ticket │ Code │ Test │ Deploy │ Email │ Slack     │
│  :8002  │ :8003│ :8004│ :8005  │ :8006 │ :8007    │
└────────────────────────────────────────────────────┘
```

## 4. Implementation

### 4.1 RAG Pipeline
- **Embeddings**: HuggingFace `all-MiniLM-L6-v2` (free, local)
- **Vector Store**: Qdrant (in-memory or local server)
- **LLM**: Gemini `gemini-2.0-flash-exp` (free tier)
- **Chain**: LangChain LCEL (retriever → prompt → LLM → parser)

### 4.2 Agents
- Built with `create_tool_calling_agent` + `AgentExecutor`
- Role-specific system prompts and tool sets
- RAG context injected into every request

### 4.3 Tool Services
- Each tool is an independent FastAPI microservice
- LangChain wraps them as `StructuredTool` objects
- Stateless REST API design

### 4.4 Mistral Endpoint
- `/mistral` proxies requests to Mistral API
- Used for code generation, testing, documentation

## 5. Experiments and Metrics

| Metric | Target | Description |
|--------|--------|-------------|
| RAG Hit Rate | ≥ 80% | Retrieved chunks contain relevant info |
| MRR | ≥ 0.7 | Mean Reciprocal Rank of relevant results |
| Latency | < 5s | RAG retrieve + generate time |
| Task Completion | ≥ 90% | Agent completes assigned tasks |
| Tool Success Rate | ≥ 95% | Tool calls return valid responses |

## 6. Discussion and Future Work
- Add MLOps pipeline (MLflow) for experiment tracking
- Role-based access control (RBAC)
- Multi-tenant support for multiple teams
- Persistent memory via Redis for agent state
- Production Qdrant cluster with real document ingestion

## 7. Conclusion

Auto-Dev Office provides a modular, free-tier-compatible foundation for
autonomous software offices. The architecture separates concerns cleanly:
agents reason, tools act, and RAG grounds everything in real data.
