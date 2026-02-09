from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TicketCreate(BaseModel):
    subject: str
    description: str

class TicketResponse(BaseModel):
    id: int
    subject: str
    description: str
    priority: str
    category: Optional[str]
    sentiment: Optional[str]
    status: str
    assigned_team: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
