from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import logging

from app.core.database import get_db
from app.models.user import User
from app.schemas.auth import LoginRequest, TokenResponse
from app.core.security import create_access_token
from app.services.audit import log_action

router = APIRouter(prefix="/auth", tags=["Auth"])
logger = logging.getLogger(__name__)


@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    
    try:
        user = db.query(User).filter(User.email == data.email).first()

        if not user:
            logger.info(f"Creating new user: {data.email}")
            user = User(email=data.email, role="user")
            db.add(user)
            db.commit()
            db.refresh(user)

        token = create_access_token(
            data={"user_id": user.id, "role": user.role}
        )

        log_action(
            db=db,
            action="LOGIN",
            user_id=user.id,
            entity="User",
            entity_id=user.id
        )

        logger.info(f"Login success user_id={user.id}")
        return {"access_token": token, "token_type": "bearer"}

    except Exception as e:
        logger.exception("Login failed")
        raise HTTPException(status_code=500, detail="Login failed")
