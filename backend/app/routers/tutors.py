"""Jornada do tutor: cadastro e painel de desafios (RF-002)."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.deps import get_tutor_profile, require_complete_tutor

router = APIRouter(prefix="/tutors", tags=["tutores"])


@router.get("/me", response_model=schemas.TutorProfileOut)
def get_my_profile(tutor: models.TutorProfile = Depends(get_tutor_profile)):
    return tutor


@router.put("/me", response_model=schemas.TutorProfileOut)
def update_my_profile(
    payload: schemas.TutorProfileIn,
    tutor: models.TutorProfile = Depends(get_tutor_profile),
    db: Session = Depends(get_db),
):
    for field, value in payload.model_dump().items():
        setattr(tutor, field, value)
    db.commit()
    db.refresh(tutor)
    return tutor


@router.get("/me/challenges", response_model=list[schemas.ChallengeOut])
def my_challenges(
    tutor: models.TutorProfile = Depends(require_complete_tutor),
    db: Session = Depends(get_db),
):
    return (
        db.query(models.Challenge)
        .filter(models.Challenge.tutor_id == tutor.id)
        .order_by(models.Challenge.created_at.desc())
        .all()
    )