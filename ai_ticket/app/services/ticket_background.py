import logging
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.ticket import Ticket
from app.models.audit_log import AuditLog
from app.services.ai.classifier import classify_ticket
from app.services.team_router import assign_team

logger = logging.getLogger(__name__)


def process_ticket_ai(ticket_id: int, subject: str, description: str):
    db: Session = SessionLocal()

    try:
        ai = classify_ticket(subject, description)

        ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
        if not ticket:
            return

        ticket.priority = ai["priority"]
        ticket.category = ai["category"]
        ticket.sentiment = ai["sentiment"]
        ticket.assigned_team = assign_team(ai["category"])

        db.add(
            AuditLog(
                action="AI_CLASSIFIED",
                entity="Ticket",
                entity_id=ticket_id
            )
        )

        db.commit()
        logger.info(f"AI processed ticket {ticket_id}")

    except Exception:
        logger.exception("Background AI failed")

    finally:
        db.close()
