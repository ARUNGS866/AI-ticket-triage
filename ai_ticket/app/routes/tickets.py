import logging
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.core.deps import get_current_user, require_role
from app.models.ticket import Ticket
from app.models.audit_log import AuditLog
from app.schemas.ticket import TicketCreate, TicketResponse
from app.services.ticket_background import process_ticket_ai

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/tickets", tags=["Tickets"])


@router.post("/", response_model=TicketResponse)
def create_ticket(
    ticket: TicketCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    try:
        new_ticket = Ticket(
            subject=ticket.subject,
            description=ticket.description,
            created_by=user["user_id"]
        )

        db.add(new_ticket)
        db.commit()
        db.refresh(new_ticket)

        db.add(
            AuditLog(
                action="TICKET_CREATED",
                user_id=user["user_id"],
                entity="Ticket",
                entity_id=new_ticket.id
            )
        )
        db.commit()

        background_tasks.add_task(
            process_ticket_ai,
            new_ticket.id,
            ticket.subject,
            ticket.description
        )

        return new_ticket

    except Exception:
        logger.exception("Ticket creation failed")
        raise HTTPException(status_code=500, detail="Ticket creation failed")


@router.get("/", response_model=List[TicketResponse])
def list_tickets(
    status: Optional[str] = Query(None),
    priority: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(20, le=100),
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    query = db.query(Ticket)

    if status:
        query = query.filter(Ticket.status == status)
    if priority:
        query = query.filter(Ticket.priority == priority)

    return query.offset((page - 1) * limit).limit(limit).all()


@router.get("/all", response_model=List[TicketResponse])
def admin_all_tickets(
    db: Session = Depends(get_db),
    user=Depends(require_role("admin"))
):
    return db.query(Ticket).all()
