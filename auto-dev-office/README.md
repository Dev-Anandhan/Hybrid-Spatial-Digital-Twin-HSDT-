# Auto-Dev Office

> AI-Driven System for Autonomous Software Offices

## Architecture

| Component | Port | Description |
|-----------|------|-------------|
| **Main App** | 8080 | RAG query (`/query`) + Mistral proxy (`/mistral`) |
| **Admin Agent** | 8000 | Office Manager — planning, tickets, communication |
| **Tech Agent** | 8001 | Senior Engineer — code, tests, deployment |
| **Ticket Service** | 8002 | CRUD for project tickets |
| **Code Service** | 8003 | Code generation via Gemini |
| **Test Service** | 8004 | Test execution simulation |
| **Deploy Service** | 8005 | Deployment simulation |
| **Email Service** | 8006 | Email sending simulation |
| **Slack Service** | 8007 | Slack messaging simulation |
| **Redis** | 6379 | Agent state / caching |
| **Qdrant** | 6333 | Vector database for RAG |

## Stack

- **LLM**: Gemini 2.0 Flash (free tier) + Mistral (free tier)
- **RAG**: LangChain + Qdrant (in-memory) + HuggingFace embeddings
- **Agents**: LangChain `create_tool_calling_agent` + `AgentExecutor`
- **Tools**: FastAPI microservices (MCP-style)
- **Infra**: Docker Compose + GitHub Actions CI

## Quick Start

### 1. Configure environment
```bash
cp .env .env.local
# Edit .env.local with your API keys:
#   GOOGLE_API_KEY=your-gemini-api-key
#   MISTRAL_API_KEY=your-mistral-key
```

### 2. Run with Docker Compose
```bash
docker-compose up --build
```

### 3. Run locally (without Docker)
```bash
# Install dependencies
pip install -r requirements.txt

# Start tool services (each in a separate terminal)
uvicorn src.tools.ticket_service:app --port 8002
uvicorn src.tools.code_service:app --port 8003
uvicorn src.tools.test_service:app --port 8004
uvicorn src.tools.deploy_service:app --port 8005
uvicorn src.tools.email_service:app --port 8006
uvicorn src.tools.slack_service:app --port 8007

# Start agents
uvicorn src.agents.admin.main:app --port 8000
uvicorn src.agents.tech.main:app --port 8001

# Start main app
uvicorn src.main:app --port 8080
```

### 4. Test it
```bash
# Run tests
pytest tests/ -v

# Test RAG query
curl -X POST http://localhost:8080/query \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the project about?"}'

# Test Mistral proxy
curl -X POST http://localhost:8080/mistral \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Write a Python function to reverse a string"}'

# Test Admin Agent
curl -X POST http://localhost:8000/admin/request \
  -H "Content-Type: application/json" \
  -d '{"goal": "Plan the Q1 roadmap"}'

# Test Tech Agent
curl -X POST http://localhost:8001/tech/request \
  -H "Content-Type: application/json" \
  -d '{"spec": "Build a REST API for user management"}'

# Test Ticket Service
curl -X POST http://localhost:8002/tickets \
  -H "Content-Type: application/json" \
  -d '{"title": "Bug fix", "description": "Fix login issue"}'
```

## Project Structure

```
auto-dev-office/
├── src/
│   ├── main.py                    # Main app (RAG + Mistral)
│   ├── agents/
│   │   ├── shared/
│   │   │   ├── rag.py             # LangChain RAG chain
│   │   │   ├── tools.py           # StructuredTool wrappers
│   │   │   └── utils.py           # Utilities
│   │   ├── admin/
│   │   │   ├── main.py            # Admin FastAPI app
│   │   │   ├── logic.py           # Admin agent logic
│   │   │   └── schemas.py         # Pydantic models
│   │   └── tech/
│   │       ├── main.py            # Tech FastAPI app
│   │       ├── logic.py           # Tech agent logic
│   │       └── schemas.py         # Pydantic models
│   └── tools/
│       ├── ticket_service.py      # Port 8002
│       ├── code_service.py        # Port 8003
│       ├── test_service.py        # Port 8004
│       ├── deploy_service.py      # Port 8005
│       ├── email_service.py       # Port 8006
│       └── slack_service.py       # Port 8007
├── data/
│   ├── raw/                       # PDFs, Markdown, JSON tickets
│   ├── processed/                 # Chunks, embeddings
│   └── golden_qa/                 # QA pairs for evaluation
├── tests/
├── docs/paper.md                  # IEEE-style report
├── .github/workflows/ci.yml       # GitHub Actions
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env
```
