import json
import time
import logging
from app.services.ai.client import get_llm_client

logger = logging.getLogger(__name__)

MAX_RETRIES = 3
TIMEOUT = 10


def classify_ticket(subject: str, description: str) -> dict:
    client = get_llm_client()

    prompt = f"""
You are a support ticket classifier.
Return ONLY valid JSON.

Subject: {subject}
Description: {description}

{{
  "priority": "Low | Medium | High",
  "category": "Billing | Technical | Account | General",
  "sentiment": "Positive | Neutral | Negative"
}}
"""

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            logger.info(f"AI attempt {attempt}")
            response = client.chat.completions.create(
                model="llama3-8b-8192",
                messages=[{"role": "user", "content": prompt}],
                temperature=0,
                timeout=TIMEOUT
            )
            return json.loads(response.choices[0].message.content)

        except Exception as e:
            logger.warning(f"AI failed attempt {attempt}: {e}")
            time.sleep(1)

    logger.error("AI fallback used")
    return {
        "priority": "Medium",
        "category": "General",
        "sentiment": "Neutral"
    }
