"""Vagas e candidaturas (RF-009, RF-010)."""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app import models, schemas
from app.config import LEVELS
from app.database import get_db
from app.deps import require_complete_candidate, require_complete_company
from app.notify import notify
from app.serializers import application_out, job_out

router = APIRouter(prefix="/jobs", tags=["vagas"])


@router.get("", response_model=list[schemas.JobOut])
def list_jobs(
    level: str | None = Query(default=None),
    work_model: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(models.Job).filter(models.Job.status == "open")
    if level:
        if level not in LEVELS:
            raise HTTPException(status_code=400, detail="Nível inválido")
        query = query.filter(models.Job.desired_level == level)
    if work_model:
        query = query.filter(models.Job.work_model == work_model)
    return [job_out(job) for job in query.order_by(models.Job.created_at.desc()).all()]


@router.post(
    "", response_model=schemas.JobOut, status_code=status.HTTP_201_CREATED
)
def create_job(
    payload: schemas.JobIn,
    company: models.Company = Depends(require_complete_company),
    db: Session = Depends(get_db),
):
    job = models.Job(company_id=company.id, **payload.model_dump())
    db.add(job)
    db.commit()
    db.refresh(job)
    return job_out(job)


@router.get("/{job_id}", response_model=schemas.JobOut)
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = db.get(models.Job, job_id)
    if job is None or job.status != "open":
        raise HTTPException(status_code=404, detail="Vaga não encontrada")
    return job_out(job)


@router.patch("/{job_id}", response_model=schemas.JobOut)
def update_job(
    job_id: int,
    payload: schemas.JobPatch,
    company: models.Company = Depends(require_complete_company),
    db: Session = Depends(get_db),
):
    job = db.get(models.Job, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Vaga não encontrada")
    if job.company_id != company.id:
        raise HTTPException(
            status_code=403, detail="Somente a empresa autora pode alterar a vaga"
        )
    job.status = payload.status
    db.commit()
    db.refresh(job)
    return job_out(job)


@router.post(
    "/{job_id}/applications",
    response_model=schemas.ApplicationOut,
    status_code=status.HTTP_201_CREATED,
)
def apply_to_job(
    job_id: int,
    payload: schemas.ApplicationIn,
    candidate: models.CandidateProfile = Depends(require_complete_candidate),
    db: Session = Depends(get_db),
):
    job = db.get(models.Job, job_id)
    if job is None or job.status != "open":
        raise HTTPException(
            status_code=404, detail="Vaga não encontrada ou encerrada"
        )
    existing = (
        db.query(models.Application)
        .filter(
            models.Application.job_id == job.id,
            models.Application.candidate_id == candidate.id,
        )
        .first()
    )
    if existing is not None:
        raise HTTPException(
            status_code=409, detail="Você já se candidatou a esta vaga"
        )
    application = models.Application(
        job_id=job.id,
        candidate_id=candidate.id,
        message=payload.message,
    )
    db.add(application)
    db.flush()
    notify(
        db,
        job.company.user_id,
        f"{candidate.name or 'Um candidato'} se candidatou à vaga '{job.title}'",
    )
    db.commit()
    db.refresh(application)
    return application_out(application)


@router.get("/{job_id}/applications", response_model=list[schemas.ApplicationOut])
def list_applications(
    job_id: int,
    company: models.Company = Depends(require_complete_company),
    db: Session = Depends(get_db),
):
    job = db.get(models.Job, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Vaga não encontrada")
    if job.company_id != company.id:
        raise HTTPException(status_code=403, detail="Acesso não permitido")
    applications = (
        db.query(models.Application)
        .filter(models.Application.job_id == job.id)
        .order_by(models.Application.created_at.asc())
        .all()
    )
    return [application_out(application) for application in applications]