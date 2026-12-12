"""Conversores de models para schemas de saída."""

from app import models, schemas


def submission_out(
    submission: models.Submission, include_candidate: bool = False
) -> schemas.SubmissionOut:
    evaluation = None
    if submission.evaluation is not None:
        evaluation = schemas.EvaluationOut.model_validate(submission.evaluation)
    return schemas.SubmissionOut(
        id=submission.id,
        challenge_id=submission.challenge_id,
        challenge_title=submission.challenge.title,
        challenge_level=submission.challenge.level,
        repo_url=submission.repo_url,
        notes=submission.notes,
        attempt=submission.attempt,
        status=submission.status,
        created_at=submission.created_at,
        candidate_id=submission.candidate.id if include_candidate else None,
        candidate_name=(
            (submission.candidate.name or "Candidato sem nome")
            if include_candidate
            else None
        ),
        evaluation=evaluation,
    )


def job_out(job: models.Job) -> schemas.JobOut:
    return schemas.JobOut(
        id=job.id,
        title=job.title,
        description=job.description,
        desired_level=job.desired_level,
        work_model=job.work_model,
        location=job.location,
        status=job.status,
        created_at=job.created_at,
        company_id=job.company_id,
        company_name=job.company.name or "Empresa",
    )


def application_out(application: models.Application) -> schemas.ApplicationOut:
    return schemas.ApplicationOut(
        id=application.id,
        job_id=application.job_id,
        job_title=application.job.title,
        candidate_id=application.candidate_id,
        candidate_name=application.candidate.name or "Candidato sem nome",
        message=application.message,
        status=application.status,
        created_at=application.created_at,
    )