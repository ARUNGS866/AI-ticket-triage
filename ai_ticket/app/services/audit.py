from sqlalchemy.orm import Session
from app.models.audit_log import AuditLog
import logging

logger = logging.getLogger(__name__)


def log_action(
    db: Session,
    action: str,
    user_id: int | None = None,
    entity: str | None = None,
    entity_id: int | None = None
):
    try:
        db.add(
            AuditLog(
                action=action,
                user_id=user_id,
                entity=entity,
                entity_id=entity_id
            )
        )
        db.commit()
    except Exception:
        logger.exception("Audit log failed")
        db.rollback()
