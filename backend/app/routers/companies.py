"""Jornada da empresa: cadastro e vagas (RF-007)."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.deps import get_company
from app.serializers import job_out

router = APIRouter(prefix="/companies", tags=["empresas"])


@router.get("/me", response_model=schemas.CompanyOut)
def get_my_company(company: models.Company = Depends(get_company)):
    return company


@router.put("/me", response_model=schemas.CompanyOut)
def update_my_company(
    payload: schemas.CompanyIn,
    company: models.Company = Depends(get_company),
    db: Session = Depends(get_db),
):
    for field, value in payload.model_dump().items():
        setattr(company, field, value)
    db.commit()
    db.refresh(company)
    return company


@router.get("/me/jobs", response_model=list[schemas.JobOut])
def my_jobs(
    company: models.Company = Depends(get_company),
    db: Session = Depends(get_db),
):
    jobs = (
        db.query(models.Job)
        .filter(models.Job.company_id == company.id)
        .order_by(models.Job.created_at.desc())
        .all()
    )
    return [job_out(job) for job in jobs]