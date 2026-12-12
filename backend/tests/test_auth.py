"""Testes de cadastro, login e autorização por papel (RF-001, RN-001)."""

from conftest import PASSWORD


def test_health_and_root(client):
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").json()["name"] == "Connect People API"


def test_register_returns_token_and_me(client):
    response = client.post(
        "/auth/register",
        json={"email": "novo@test.com", "password": PASSWORD, "role": "candidato"},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["user"]["role"] == "candidato"
    me = client.get(
        "/auth/me", headers={"Authorization": f"Bearer {body['access_token']}"}
    )
    assert me.status_code == 200
    assert me.json()["email"] == "novo@test.com"


def test_register_duplicate_email_conflict(client):
    payload = {"email": "dup@test.com", "password": PASSWORD, "role": "tutor"}
    assert client.post("/auth/register", json=payload).status_code == 201
    assert client.post("/auth/register", json=payload).status_code == 409


def test_register_validation(client):
    short = {"email": "x@test.com", "password": "123", "role": "tutor"}
    assert client.post("/auth/register", json=short).status_code == 422
    bad_role = {"email": "x@test.com", "password": PASSWORD, "role": "admin"}
    assert client.post("/auth/register", json=bad_role).status_code == 422


def test_login_and_wrong_password(client):
    client.post(
        "/auth/register",
        json={"email": "login@test.com", "password": PASSWORD, "role": "empresa"},
    )
    ok = client.post(
        "/auth/login", data={"username": "login@test.com", "password": PASSWORD}
    )
    assert ok.status_code == 200
    assert ok.json()["user"]["role"] == "empresa"
    wrong = client.post(
        "/auth/login", data={"username": "login@test.com", "password": "errada123"}
    )
    assert wrong.status_code == 401


def test_me_requires_token(client):
    assert client.get("/auth/me").status_code == 401
    assert (
        client.get("/auth/me", headers={"Authorization": "Bearer invalido"}).status_code
        == 401
    )


def test_role_based_access(client, candidate_factory):
    candidate = candidate_factory()
    assert client.get("/tutors/me", headers=candidate["headers"]).status_code == 403
    assert client.get("/companies/me", headers=candidate["headers"]).status_code == 403
    assert client.post("/auth/logout").status_code == 200