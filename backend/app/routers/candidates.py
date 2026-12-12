"""Jornada do candidato: perfil, submissões, busca e progressão."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import distinct, func, or_
from sqlalchemy.orm import Session

from app import models, schemas
from app.config import APPROVALS_FOR_PROMOTION, LEVELS
from app.database import get_db
from app.deps import (
    get_candidate_profile,
    require_complete_company,
    require_complete_tutor,
)
from app.notify import notify
from app.serializers import application_out, submission_out

router = APIRouter(prefix="/candidates", tags=["candidatos"])


@router.get("/me", response_model=schemas.CandidateProfileOut)
def get_my_profile(
    candidate: models.CandidateProfile = Depends(get_candidate_profile),
):
    return candidate


@router.put("/me", response_model=schemas.CandidateProfileOut)
def update_my_profile(
    payload: schemas.CandidateProfileIn,
    candidate: models.CandidateProfile = Depends(get_candidate_profile),
    db: Session = Depends(get_db),
):
    for field, value in payload.model_dump().items():
        setattr(candidate, field, value)
    db.commit()
    db.refresh(candidate)
    return candidate


@router.get("/me/submissions", response_model=list[schemas.SubmissionOut])
def my_submissions(
    candidate: models.CandidateProfile = Depends(get_candidate_profile),
    db: Session = Depends(get_db),
):
    submissions = (
        db.query(models.Submission)
        .filter(models.Submission.candidate_id == candidate.id)
        .order_by(models.Submission.created_at.desc())
        .all()
    )
    return [submission_out(submission) for submission in submissions]


@router.get("/me/applications", response_model=list[schemas.ApplicationOut])
def my_applications(
    candidate: models.CandidateProfile = Depends(get_candidate_profile),
    db: Session = Depends(get_db),
):
    applications = (
        db.query(models.Application)
        .filter(models.Application.candidate_id == candidate.id)
        .order_by(models.Application.created_at.desc())
        .all()
    )
    return [application_out(application) for application in applications]


@router.get("/me/notifications", response_model=list[schemas.NotificationOut])
def my_notifications(
    candidate: models.CandidateProfile = Depends(get_candidate_profile),
    db: Session = Depends(get_db),
):
    return (
        db.query(models.Notification)
        .filter(models.Notification.user_id == candidate.user_id)
        .order_by(models.Notification.created_at.desc())
        .limit(50)
        .all()
    )


@router.post("/me/notifications/read")
def mark_notifications_read(
    candidate: models.CandidateProfile = Depends(get_candidate_profile),
    db: Session = Depends(get_db),
):
    db.query(models.Notification).filter(
        models.Notification.user_id == candidate.user_id,
        models.Notification.read.is_(False),
    ).update({"read": True})
    db.commit()
    return {"detail": "Notificações marcadas como lidas"}


@router.get("/search", response_model=list[schemas.CandidateSearchOut])
def search_candidates(
    level: str | None = None,
    skill: str | None = None,
    available: bool | None = None,
    _company: models.Company = Depends(require_complete_company),
    db: Session = Depends(get_db),
):
    query = db.query(models.CandidateProfile).filter(
        models.CandidateProfile.public.is_(True),
        models.CandidateProfile.name != "",
        or_(
            models.CandidateProfile.summary != "",
            models.CandidateProfile.skills != "",
            models.CandidateProfile.linkedin_url != "",
        ),
    )
    if level:
        if level not in LEVELS:
            raise HTTPException(status_code=400, detail="Nível inválido")
        query = query.filter(models.CandidateProfile.level == level)
    if available is not None:
        query = query.filter(models.CandidateProfile.available.is_(available))
    if skill:
        query = query.filter(models.CandidateProfile.skills.ilike(f"%{skill}%"))
    profiles = query.order_by(models.CandidateProfile.id).all()
    return [
        schemas.CandidateSearchOut(
            id=profile.id,
            name=profile.name,
            summary=profile.summary,
            skills=[s.strip() for s in profile.skills.split(",") if s.strip()],
            city=profile.city,
            level=profile.level,
            available=profile.available,
        )
        for profile in profiles
    ]


@router.get("/{candidate_id}/public", response_model=schemas.PublicProfileOut)
def public_profile(candidate_id: int, db: Session = Depends(get_db)):
    candidate = db.get(models.CandidateProfile, candidate_id)
    if candidate is None or not candidate.public:
        raise HTTPException(status_code=404, detail="Perfil não encontrado")
    submissions = (
        db.query(models.Submission)
        .filter(
            models.Submission.candidate_id == candidate.id,
            models.Submission.status != "pending",
        )
        .order_by(models.Submission.created_at.desc())
        .all()
    )
    history = [
        schemas.PublicHistoryItem(
            challenge_title=submission.challenge.title,
            challenge_level=submission.challenge.level,
            status=submission.status,
            feedback=submission.evaluation.feedback if submission.evaluation else None,
            evaluated_at=(
                submission.evaluation.created_at if submission.evaluation else None
            ),
        )
        for submission in submissions
    ]
    return schemas.PublicProfileOut(
        id=candidate.id,
        name=candidate.name or "Candidato",
        summary=candidate.summary,
        skills=[s.strip() for s in candidate.skills.split(",") if s.strip()],
        linkedin_url=candidate.linkedin_url,
        city=candidate.city,
        level=candidate.level,
        available=candidate.available,
        history=history,
    )


@router.post("/{candidate_id}/promote", response_model=schemas.PromotionOut)
def promote_candidate(
    candidate_id: int,
    _tutor: models.TutorProfile = Depends(require_complete_tutor),
    db: Session = Depends(get_db),
):
    candidate = db.get(models.CandidateProfile, candidate_id)
    if candidate is None:
        raise HTTPException(status_code=404, detail="Candidato não encontrado")
    if candidate.level not in LEVELS or LEVELS.index(candidate.level) >= len(LEVELS) - 1:
        raise HTTPException(
            status_code=400, detail="Candidato já está no nível máximo"
        )
    approvals = (
        db.query(func.count(distinct(models.Submission.challenge_id)))
        .join(models.Challenge, models.Submission.challenge_id == models.Challenge.id)
        .filter(
            models.Submission.candidate_id == candidate.id,
            models.Submission.status == "approved",
            models.Challenge.level == candidate.level,
        )
        .scalar()
        or 0
    )
    if approvals < APPROVALS_FOR_PROMOTION:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"Candidato precisa de {APPROVALS_FOR_PROMOTION} aprovações "
                f"no nível {candidate.level} (atual: {approvals})"
            ),
        )
    previous_level = candidate.level
    candidate.level = LEVELS[LEVELS.index(candidate.level) + 1]
    notify(
        db,
        candidate.user_id,
        f"Parabéns! Você avançou para o nível {candidate.level}.",
    )
    db.commit()
    return schemas.PromotionOut(
        candidate_id=candidate.id,
        previous_level=previous_level,
        new_level=candidate.level,
    )