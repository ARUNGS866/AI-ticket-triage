import os
from dotenv import load_dotenv

# 🚨 MUST be first
load_dotenv()

# 🏷️ App settings
APP_NAME = os.getenv("APP_NAME", "AI Ticket Triage System")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# 🗄️ Database
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not set")

# 🔐 Security
SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is not set")

ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60)
)

# 🤖 AI / LLM
AI_PROVIDER = os.getenv("AI_PROVIDER", "mock")
AI_MODEL = os.getenv("AI_MODEL")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
