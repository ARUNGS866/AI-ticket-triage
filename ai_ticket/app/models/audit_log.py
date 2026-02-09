from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, String
from app.core.database import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True)
    action = Column(String, nullable=False)
    user_id = Column(Integer, nullable=True)
    entity = Column(String)
    entity_id = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
