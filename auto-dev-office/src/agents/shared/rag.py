"""
RAG (Retrieval-Augmented Generation) module.
Uses LangChain + Qdrant (free, in-memory) + HuggingFace embeddings + Gemini LLM.
No Vertex AI dependency — fully free-tier compatible.
"""
from langchain_community.vectorstores import Qdrant
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv
import os

load_dotenv()

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# ---------------------------------------------------------------------------
# 1. Embeddings + Vector Store (Qdrant — free, in-memory or local server)
# ---------------------------------------------------------------------------
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

vectorstore = Qdrant.from_documents(
    documents=[],                   # populated at runtime from data/raw/
    embedding=embeddings,
    location=":memory:",            # swap for a real Qdrant URL in production
    collection_name=os.getenv("QDRANT_COLLECTION", "auto_dev_office"),
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

# ---------------------------------------------------------------------------
# 2. LLM — Gemini free tier
# ---------------------------------------------------------------------------
llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    google_api_key=GOOGLE_API_KEY,
    temperature=0.3,
)

# ---------------------------------------------------------------------------
# 3. RAG chain
# ---------------------------------------------------------------------------
prompt = ChatPromptTemplate.from_template(
    "Use the following context to answer the question.\n\n"
    "Context:\n{context}\n\n"
    "Question: {question}\n\n"
    "Answer:"
)

rag_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)


def get_rag_response(question: str) -> str:
    """Run a RAG query and return the answer string."""
    return rag_chain.invoke(question)
