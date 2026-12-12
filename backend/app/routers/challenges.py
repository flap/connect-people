"""Desafios por nível e submissões (RF-003, RF-005)."""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app import models, schemas
from app.config import LEVELS
from app.database import get_db
from app.deps import (
    require_complete_candidate,
    require_complete_tutor,
)
from app.notify import notify
from app.serializers import submission_out

router = APIRouter(prefix="/challenges", tags=["desafios"])


@router.get("", response_model=list[schemas.ChallengeOut])
def list_challenges(
    level: str | None = Query(default=None),
    active_only: bool = True,
    db: Session = Depends(get_db),
):
    query = db.query(models.Challenge)
    if active_only:
        query = query.filter(models.Challenge.active.is_(True))
    if level:
        if level not in LEVELS:
            raise HTTPException(status_code=400, detail="Nível inválido")
        query = query.filter(models.Challenge.level == level)
    return query.order_by(models.Challenge.created_at.desc()).all()


@router.post(
    "", response_model=schemas.ChallengeOut, status_code=status.HTTP_201_CREATED
)
def create_challenge(
    payload: schemas.ChallengeIn,
    tutor: models.TutorProfile = Depends(require_complete_tutor),
    db: Session = Depends(get_db),
):
    challenge = models.Challenge(tutor_id=tutor.id, **payload.model_dump())
    db.add(challenge)
    db.commit()
    db.refresh(challenge)
    return challenge


@router.get("/{challenge_id}", response_model=schemas.ChallengeOut)
def get_challenge(challenge_id: int, db: Session = Depends(get_db)):
    challenge = db.get(models.Challenge, challenge_id)
    if challenge is None:
        raise HTTPException(status_code=404, detail="Desafio não encontrado")
    return challenge


@router.patch("/{challenge_id}", response_model=schemas.ChallengeOut)
def update_challenge(
    challenge_id: int,
    payload: schemas.ChallengePatch,
    tutor: models.TutorProfile = Depends(require_complete_tutor),
    db: Session = Depends(get_db),
):
    challenge = db.get(models.Challenge, challenge_id)
    if challenge is None:
        raise HTTPException(status_code=404, detail="Desafio não encontrado")
    if challenge.tutor_id != tutor.id:
        raise HTTPException(
            status_code=403, detail="Somente o tutor autor pode alterar o desafio"
        )
    challenge.active = payload.active
    db.commit()
    db.refresh(challenge)
    return challenge


@router.post(
    "/{challenge_id}/submissions",
    response_model=schemas.SubmissionOut,
    status_code=status.HTTP_201_CREATED,
)
def submit_challenge(
    challenge_id: int,
    payload: schemas.SubmissionIn,
    candidate: models.CandidateProfile = Depends(require_complete_candidate),
    db: Session = Depends(get_db),
):
    challenge = db.get(models.Challenge, challenge_id)
    if challenge is None or not challenge.active:
        raise HTTPException(
            status_code=404, detail="Desafio não encontrado ou inativo"
        )
    if LEVELS.index(challenge.level) > LEVELS.index(candidate.level):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=(
                f"Desafio de nível {challenge.level}; seu nível atual é "
                f"{candidate.level}"
            ),
        )
    pending = (
        db.query(models.Submission)
        .filter(
            models.Submission.challenge_id == challenge.id,
            models.Submission.candidate_id == candidate.id,
            models.Submission.status == "pending",
        )
        .first()
    )
    if pending is not None:
        raise HTTPException(
            status_code=409,
            detail="Já existe uma submissão aguardando avaliação para este desafio",
        )
    attempt = (
        db.query(models.Submission)
        .filter(
            models.Submission.challenge_id == challenge.id,
            models.Submission.candidate_id == candidate.id,
        )
        .count()
        + 1
    )
    submission = models.Submission(
        challenge_id=challenge.id,
        candidate_id=candidate.id,
        repo_url=payload.repo_url,
        notes=payload.notes,
        attempt=attempt,
    )
    db.add(submission)
    db.flush()
    notify(
        db,
        challenge.tutor.user_id,
        f"Nova submissão de {candidate.name or 'um candidato'} "
        f"no desafio '{challenge.title}'",
    )
    db.commit()
    db.refresh(submission)
    return submission_out(submission)