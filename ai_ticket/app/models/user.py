from sqlalchemy import Column, Integer, String, Index
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False)
    role = Column(String, nullable=False)

    __table_args__ = (
        Index("ix_users_email", "email"),
    )
