"""Schemas de entrada e saída (Pydantic v2)."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

Role = Literal["candidato", "tutor", "empresa"]
Level = Literal["iniciante", "junior", "pleno", "senior"]
Verdict = Literal["approved", "rejected"]
WorkModel = Literal["remoto", "hibrido", "presencial"]


class RegisterIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    role: Role


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    role: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


class CandidateProfileIn(BaseModel):
    name: str = Field(default="", max_length=120)
    summary: str = Field(default="", max_length=2000)
    skills: str = Field(default="", max_length=500)
    linkedin_url: str = Field(default="", max_length=300)
    city: str = Field(default="", max_length=120)
    public: bool = True
    available: bool = True

    @field_validator("linkedin_url")
    @classmethod
    def validate_linkedin(cls, value: str) -> str:
        value = value.strip()
        if value and not (
            value.startswith(("http://", "https://")) and "linkedin.com" in value
        ):
            raise ValueError("Informe uma URL válida do LinkedIn")
        return value


class CandidateProfileOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    summary: str
    skills: str
    linkedin_url: str
    city: str
    level: str
    public: bool
    available: bool
    is_complete: bool


class TutorProfileIn(BaseModel):
    name: str = Field(default="", max_length=120)
    area: str = Field(default="", max_length=120)
    bio: str = Field(default="", max_length=2000)


class TutorProfileOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    area: str
    bio: str
    is_complete: bool


class CompanyIn(BaseModel):
    name: str = Field(default="", max_length=160)
    segment: str = Field(default="", max_length=120)
    website: str = Field(default="", max_length=300)
    description: str = Field(default="", max_length=2000)

    @field_validator("website")
    @classmethod
    def validate_website(cls, value: str) -> str:
        value = value.strip()
        if value and not value.startswith(("http://", "https://")):
            raise ValueError("Informe uma URL válida (http/https)")
        return value


class CompanyOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    segment: str
    website: str
    description: str
    is_complete: bool


class ChallengeIn(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=10, max_length=4000)
    level: Level
    criteria: str = Field(min_length=10, max_length=4000)
    suggested_days: int = Field(default=7, ge=1, le=90)


class ChallengePatch(BaseModel):
    active: bool


class ChallengeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    level: str
    criteria: str
    suggested_days: int
    active: bool
    created_at: datetime
    tutor_id: int


class SubmissionIn(BaseModel):
    repo_url: str = Field(min_length=10, max_length=500)
    notes: str = Field(default="", max_length=2000)

    @field_validator("repo_url")
    @classmethod
    def validate_repo(cls, value: str) -> str:
        value = value.strip()
        if not value.startswith(("http://", "https://")):
            raise ValueError("Informe a URL do repositório (http/https)")
        return value


class EvaluationIn(BaseModel):
    verdict: Verdict
    feedback: str = Field(min_length=10, max_length=4000)


class EvaluationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    verdict: str
    feedback: str
    created_at: datetime
    tutor_id: int


class SubmissionOut(BaseModel):
    id: int
    challenge_id: int
    challenge_title: str
    challenge_level: str
    repo_url: str
    notes: str
    attempt: int
    status: str
    created_at: datetime
    candidate_id: int | None = None
    candidate_name: str | None = None
    evaluation: EvaluationOut | None = None


class JobIn(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=10, max_length=4000)
    desired_level: Level
    work_model: WorkModel
    location: str = Field(default="", max_length=160)


class JobPatch(BaseModel):
    status: Literal["open", "closed"]


class JobOut(BaseModel):
    id: int
    title: str
    description: str
    desired_level: str
    work_model: str
    location: str
    status: str
    created_at: datetime
    company_id: int
    company_name: str


class ApplicationIn(BaseModel):
    message: str = Field(default="", max_length=2000)


class ApplicationOut(BaseModel):
    id: int
    job_id: int
    job_title: str
    candidate_id: int
    candidate_name: str
    message: str
    status: str
    created_at: datetime


class PublicHistoryItem(BaseModel):
    challenge_title: str
    challenge_level: str
    status: str
    feedback: str | None = None
    evaluated_at: datetime | None = None


class PublicProfileOut(BaseModel):
    id: int
    name: str
    summary: str
    skills: list[str]
    linkedin_url: str
    city: str
    level: str
    available: bool
    history: list[PublicHistoryItem]


class CandidateSearchOut(BaseModel):
    id: int
    name: str
    summary: str
    skills: list[str]
    city: str
    level: str
    available: bool


class NotificationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    message: str
    read: bool
    created_at: datetime


class PromotionOut(BaseModel):
    candidate_id: int
    previous_level: str
    new_level: str