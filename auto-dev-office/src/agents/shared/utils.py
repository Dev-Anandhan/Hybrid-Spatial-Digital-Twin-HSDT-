"""
Shared utilities for Auto-Dev Office.
"""
import os
import logging
import redis
from dotenv import load_dotenv

load_dotenv()


# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------
def get_logger(name: str) -> logging.Logger:
    """Return a configured logger."""
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(
            logging.Formatter("[%(asctime)s] %(name)s %(levelname)s — %(message)s")
        )
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger


# ---------------------------------------------------------------------------
# Redis client
# ---------------------------------------------------------------------------
def get_redis_client() -> redis.Redis:
    """Return a Redis client using env vars."""
    return redis.Redis(
        host=os.getenv("REDIS_HOST", "localhost"),
        port=int(os.getenv("REDIS_PORT", 6379)),
        decode_responses=True,
    )


# ---------------------------------------------------------------------------
# Config loader
# ---------------------------------------------------------------------------
def get_env(key: str, default: str = "") -> str:
    """Get an environment variable with an optional default."""
    return os.getenv(key, default)
