"""Modelos de dados (SQLAlchemy)."""

from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship

from app.database import Base


def utcnow() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, nullable=False)  # candidato | tutor | empresa
    created_at = Column(DateTime, default=utcnow, nullable=False)

    candidate_profile = relationship(
        "CandidateProfile", back_populates="user", uselist=False, cascade="all, delete-orphan"
    )
    tutor_profile = relationship(
        "TutorProfile", back_populates="user", uselist=False, cascade="all, delete-orphan"
    )
    company = relationship(
        "Company", back_populates="user", uselist=False, cascade="all, delete-orphan"
    )
    notifications = relationship(
        "Notification", back_populates="user", cascade="all, delete-orphan"
    )


class CandidateProfile(Base):
    __tablename__ = "candidate_profiles"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    name = Column(String, default="", nullable=False)
    summary = Column(Text, default="", nullable=False)
    skills = Column(String, default="", nullable=False)  # separadas por vírgula
    linkedin_url = Column(String, default="", nullable=False)
    city = Column(String, default="", nullable=False)
    level = Column(String, default="iniciante", nullable=False)
    public = Column(Boolean, default=True, nullable=False)
    available = Column(Boolean, default=True, nullable=False)

    user = relationship("User", back_populates="candidate_profile")
    submissions = relationship(
        "Submission", back_populates="candidate", cascade="all, delete-orphan"
    )
    applications = relationship(
        "Application", back_populates="candidate", cascade="all, delete-orphan"
    )

    @property
    def is_complete(self) -> bool:
        return bool(self.name and (self.summary or self.skills or self.linkedin_url))


class TutorProfile(Base):
    __tablename__ = "tutor_profiles"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    name = Column(String, default="", nullable=False)
    area = Column(String, default="", nullable=False)
    bio = Column(Text, default="", nullable=False)

    user = relationship("User", back_populates="tutor_profile")
    challenges = relationship("Challenge", back_populates="tutor")

    @property
    def is_complete(self) -> bool:
        return bool(self.name and self.area and self.bio)


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    name = Column(String, default="", nullable=False)
    segment = Column(String, default="", nullable=False)
    website = Column(String, default="", nullable=False)
    description = Column(Text, default="", nullable=False)

    user = relationship("User", back_populates="company")
    jobs = relationship("Job", back_populates="company", cascade="all, delete-orphan")

    @property
    def is_complete(self) -> bool:
        return bool(self.name and self.segment and self.description)


class Challenge(Base):
    __tablename__ = "challenges"

    id = Column(Integer, primary_key=True)
    tutor_id = Column(Integer, ForeignKey("tutor_profiles.id"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    level = Column(String, nullable=False)
    criteria = Column(Text, nullable=False)
    suggested_days = Column(Integer, default=7, nullable=False)
    active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=utcnow, nullable=False)

    tutor = relationship("TutorProfile", back_populates="challenges")
    submissions = relationship(
        "Submission", back_populates="challenge", cascade="all, delete-orphan"
    )


class Submission(Base):
    __tablename__ = "submissions"
    __table_args__ = (
        UniqueConstraint(
            "challenge_id", "candidate_id", "attempt", name="uq_submission_attempt"
        ),
    )

    id = Column(Integer, primary_key=True)
    challenge_id = Column(Integer, ForeignKey("challenges.id"), nullable=False)
    candidate_id = Column(Integer, ForeignKey("candidate_profiles.id"), nullable=False)
    repo_url = Column(String, nullable=False)
    notes = Column(Text, default="", nullable=False)
    attempt = Column(Integer, default=1, nullable=False)
    status = Column(String, default="pending", nullable=False)  # pending|approved|rejected
    created_at = Column(DateTime, default=utcnow, nullable=False)

    challenge = relationship("Challenge", back_populates="submissions")
    candidate = relationship("CandidateProfile", back_populates="submissions")
    evaluation = relationship(
        "Evaluation", back_populates="submission", uselist=False, cascade="all, delete-orphan"
    )


class Evaluation(Base):
    __tablename__ = "evaluations"

    id = Column(Integer, primary_key=True)
    submission_id = Column(Integer, ForeignKey("submissions.id"), unique=True, nullable=False)
    tutor_id = Column(Integer, ForeignKey("tutor_profiles.id"), nullable=False)
    verdict = Column(String, nullable=False)  # approved | rejected
    feedback = Column(Text, nullable=False)
    created_at = Column(DateTime, default=utcnow, nullable=False)

    submission = relationship("Submission", back_populates="evaluation")
    tutor = relationship("TutorProfile")


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    desired_level = Column(String, nullable=False)
    work_model = Column(String, nullable=False)  # remoto | hibrido | presencial
    location = Column(String, default="", nullable=False)
    status = Column(String, default="open", nullable=False)  # open | closed
    created_at = Column(DateTime, default=utcnow, nullable=False)

    company = relationship("Company", back_populates="jobs")
    applications = relationship(
        "Application", back_populates="job", cascade="all, delete-orphan"
    )


class Application(Base):
    __tablename__ = "applications"
    __table_args__ = (
        UniqueConstraint("job_id", "candidate_id", name="uq_application_job_candidate"),
    )

    id = Column(Integer, primary_key=True)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)
    candidate_id = Column(Integer, ForeignKey("candidate_profiles.id"), nullable=False)
    message = Column(Text, default="", nullable=False)
    status = Column(String, default="submitted", nullable=False)
    created_at = Column(DateTime, default=utcnow, nullable=False)

    job = relationship("Job", back_populates="applications")
    candidate = relationship("CandidateProfile", back_populates="applications")


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    message = Column(String, nullable=False)
    read = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=utcnow, nullable=False)

    user = relationship("User", back_populates="notifications")