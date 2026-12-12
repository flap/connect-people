"""Avaliação de submissões com feedback (RF-004)."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.deps import get_current_user, require_complete_tutor
from app.notify import notify
from app.serializers import submission_out

router = APIRouter(prefix="/submissions", tags=["submissões"])


def _get_submission(db: Session, submission_id: int) -> models.Submission:
    submission = db.get(models.Submission, submission_id)
    if submission is None:
        raise HTTPException(status_code=404, detail="Submissão não encontrada")
    return submission


@router.get("/pending", response_model=list[schemas.SubmissionOut])
def pending_submissions(
    _tutor: models.TutorProfile = Depends(require_complete_tutor),
    db: Session = Depends(get_db),
):
    submissions = (
        db.query(models.Submission)
        .filter(models.Submission.status == "pending")
        .order_by(models.Submission.created_at.asc())
        .all()
    )
    return [submission_out(submission, include_candidate=True) for submission in submissions]


@router.get("/{submission_id}", response_model=schemas.SubmissionOut)
def get_submission(
    submission_id: int,
    user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    submission = _get_submission(db, submission_id)
    if user.role == "candidato":
        if submission.candidate.user_id != user.id:
            raise HTTPException(status_code=403, detail="Acesso não permitido")
    elif user.role != "tutor":
        raise HTTPException(status_code=403, detail="Acesso não permitido")
    return submission_out(submission, include_candidate=True)


@router.post(
    "/{submission_id}/evaluation",
    response_model=schemas.SubmissionOut,
    status_code=status.HTTP_201_CREATED,
)
def evaluate_submission(
    submission_id: int,
    payload: schemas.EvaluationIn,
    tutor: models.TutorProfile = Depends(require_complete_tutor),
    db: Session = Depends(get_db),
):
    submission = _get_submission(db, submission_id)
    if submission.status != "pending":
        raise HTTPException(
            status_code=409, detail="Esta submissão já foi avaliada"
        )
    evaluation = models.Evaluation(
        submission_id=submission.id,
        tutor_id=tutor.id,
        verdict=payload.verdict,
        feedback=payload.feedback,
    )
    submission.status = payload.verdict
    db.add(evaluation)
    db.flush()
    notify(
        db,
        submission.candidate.user_id,
        f"Seu desafio '{submission.challenge.title}' foi avaliado: "
        f"{'aprovado' if payload.verdict == 'approved' else 'reprovado'}.",
    )
    db.commit()
    db.refresh(submission)
    return submission_out(submission, include_candidate=True)