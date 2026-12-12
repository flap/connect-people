"""Notificações internas do usuário autenticado (RF-012)."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.deps import get_current_user

router = APIRouter(prefix="/notifications", tags=["notificações"])


@router.get("", response_model=list[schemas.NotificationOut])
def my_notifications(
    user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return (
        db.query(models.Notification)
        .filter(models.Notification.user_id == user.id)
        .order_by(models.Notification.created_at.desc())
        .limit(50)
        .all()
    )


@router.post("/read")
def mark_notifications_read(
    user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    db.query(models.Notification).filter(
        models.Notification.user_id == user.id,
        models.Notification.read.is_(False),
    ).update({"read": True})
    db.commit()
    return {"detail": "Notificações marcadas como lidas"}