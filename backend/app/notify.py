"""Notificações internas (RF-012).

No MVP as notificações ficam persistidas e disponíveis via API. O envio por
e-mail pode ser plugado aqui (SMTP/SES) sem alterar os chamadores.
"""

from sqlalchemy.orm import Session

from app import models


def notify(db: Session, user_id: int, message: str) -> models.Notification:
    notification = models.Notification(user_id=user_id, message=message)
    db.add(notification)
    return notification