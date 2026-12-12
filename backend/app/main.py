"""Aplicação FastAPI do Connect People."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import CORS_ORIGINS
from app.database import init_db
from app.routers import (
    auth,
    candidates,
    challenges,
    companies,
    jobs,
    notifications,
    submissions,
    tutors,
)

app = FastAPI(
    title="Connect People API",
    description=(
        "API da plataforma Connect People: desafios por nível, avaliação "
        "com feedback, perfis profissionais, vagas e candidaturas."
    ),
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(candidates.router)
app.include_router(tutors.router)
app.include_router(challenges.router)
app.include_router(submissions.router)
app.include_router(companies.router)
app.include_router(jobs.router)
app.include_router(notifications.router)

init_db()


@app.get("/", tags=["health"])
def root():
    return {"name": "Connect People API", "docs": "/docs", "health": "/health"}


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}