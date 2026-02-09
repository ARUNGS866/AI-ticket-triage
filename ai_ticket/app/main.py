import logging
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.database import Base, engine
from app.models import user, ticket, audit_log
from app.routes import auth, tickets

# -------------------------------------------------
# Logging configuration
# -------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

logger = logging.getLogger(__name__)

# -------------------------------------------------
# FastAPI application
# -------------------------------------------------
app = FastAPI(
    title="AI Ticket Triage System",
    version="1.0.0"
)

# -------------------------------------------------
# Database initialization
# NOTE: OK for demo / showcase. Use Alembic in prod.
# -------------------------------------------------
Base.metadata.create_all(bind=engine)
logger.info("Database tables ensured")

# -------------------------------------------------
# Health check
# -------------------------------------------------
@app.get("/health")
def health():
    return {"status": "OK"}

# -------------------------------------------------
# Global exception handler
# -------------------------------------------------
@app.exception_handler(Exception)
async def global_error_handler(request: Request, exc: Exception):
    logger.exception("Unhandled exception occurred")
    return JSONResponse(
        status_code=500,
        content={
            "message": "Internal server error"
        }
    )

# -------------------------------------------------
# Routers
# -------------------------------------------------
app.include_router(auth.router)
app.include_router(tickets.router)

logger.info("Application startup complete")
