from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)

    subject = Column(String, nullable=False)
    description = Column(Text, nullable=False)

    priority = Column(String, default="Medium")
    category = Column(String, nullable=True)
    sentiment = Column(String, nullable=True)

    status = Column(String, default="Open")
    assigned_team = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    
    

    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    creator = relationship("User", foreign_keys=[created_by])

    __table_args__ = (
        Index("ix_tickets_created_by", "created_by"),
        
        Index("ix_tickets_status", "status"),
        Index("ix_tickets_priority", "priority"),
        Index("ix_tickets_created_at", "created_at"),
        Index("ix_tickets_status_priority", "status", "priority"),
    )
