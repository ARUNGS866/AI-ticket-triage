from pydantic import BaseModel
from typing import Optional
from datetime import datetime


# Used when creating a user (optional – good for future)
class UserCreate(BaseModel):
    email: str
    role: Optional[str] = "user"


# Used when returning user data in APIs
class UserResponse(BaseModel):
    id: int
    email: str
    role: str
    created_at: datetime

    class Config:
        from_attributes = True


# Used internally after decoding JWT
class TokenPayload(BaseModel):
    user_id: int
    role: str
