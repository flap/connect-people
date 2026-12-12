"""Fixtures compartilhadas: banco de testes isolado e factories de usuários."""

import os
import sys

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import Base, get_db  # noqa: E402
from app.main import app  # noqa: E402

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(
    bind=engine, autoflush=False, expire_on_commit=False
)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

PASSWORD = "senha12345"


@pytest.fixture(autouse=True)
def clean_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield


@pytest.fixture
def client():
    return TestClient(app)


def _register(client: TestClient, role: str, email: str) -> dict:
    response = client.post(
        "/auth/register",
        json={"email": email, "password": PASSWORD, "role": role},
    )
    assert response.status_code == 201, response.text
    body = response.json()
    return {
        "headers": {"Authorization": f"Bearer {body['access_token']}"},
        "user": body["user"],
    }


@pytest.fixture
def candidate_factory(client):
    def make(email="candidato@test.com", **overrides):
        auth = _register(client, "candidato", email)
        payload = {
            "name": "Ana Silva",
            "summary": "Desenvolvedora backend em transição de carreira",
            "skills": "python, fastapi, sql",
            "linkedin_url": "",
            "city": "Remoto",
            "public": True,
            "available": True,
        }
        payload.update(overrides)
        response = client.put("/candidates/me", json=payload, headers=auth["headers"])
        assert response.status_code == 200, response.text
        profile = response.json()
        return {**auth, "id": profile["id"], "profile": profile}

    return make


@pytest.fixture
def tutor_factory(client):
    def make(email="tutor@test.com", **overrides):
        auth = _register(client, "tutor", email)
        payload = {
            "name": "Tito Mentor",
            "area": "Backend Python",
            "bio": "Mentor voluntário com 10 anos de experiência",
        }
        payload.update(overrides)
        response = client.put("/tutors/me", json=payload, headers=auth["headers"])
        assert response.status_code == 200, response.text
        profile = response.json()
        return {**auth, "id": profile["id"], "profile": profile}

    return make


@pytest.fixture
def company_factory(client):
    def make(email="empresa@test.com", **overrides):
        auth = _register(client, "empresa", email)
        payload = {
            "name": "ACME Tech",
            "segment": "Tecnologia",
            "website": "https://acme.example.com",
            "description": "Empresa de tecnologia em crescimento",
        }
        payload.update(overrides)
        response = client.put("/companies/me", json=payload, headers=auth["headers"])
        assert response.status_code == 200, response.text
        profile = response.json()
        return {**auth, "id": profile["id"], "profile": profile}

    return make


def create_challenge(client, headers, **overrides):
    payload = {
        "title": "API de tarefas",
        "description": "Construa uma API REST de tarefas com FastAPI",
        "level": "iniciante",
        "criteria": "Código organizado, testes e README",
        "suggested_days": 7,
    }
    payload.update(overrides)
    response = client.post("/challenges", json=payload, headers=headers)
    assert response.status_code == 201, response.text
    return response.json()