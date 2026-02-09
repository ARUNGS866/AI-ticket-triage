from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import DATABASE_URL
import logging
logger = logging.getLogger(__name__)

try:
    engine = create_engine(DATABASE_URL)
    logger.info("Database engine created")
except Exception as e:
    logger.exception("Database connection failed")
    raise

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
