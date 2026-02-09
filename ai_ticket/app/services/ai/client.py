import logging
from groq import Groq
from app.core import config

logger = logging.getLogger(__name__)


def get_llm_client():
    if config.AI_PROVIDER != "groq":
        raise RuntimeError("Unsupported AI provider")

    if not config.GROQ_API_KEY:
        raise RuntimeError("GROQ_API_KEY missing")

    logger.info("Groq LLM initialized")
    return Groq(api_key=config.GROQ_API_KEY)
