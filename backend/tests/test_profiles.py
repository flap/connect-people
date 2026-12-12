"""Testes de perfis, validação de LinkedIn e busca de profissionais (RF-006/008, RN-006)."""

from conftest import PASSWORD


def test_candidate_profile_validation_and_completeness(client, candidate_factory):
    candidate = candidate_factory()
    assert candidate["profile"]["is_complete"] is True
    invalid = client.put(
        "/candidates/me",
        json={
            "name": "Ana",
            "linkedin_url": "https://example.com/ana",
        },
        headers=candidate["headers"],
    )
    assert invalid.status_code == 422
    valid = client.put(
        "/candidates/me",
        json={
            "name": "Ana",
            "summary": "",
            "skills": "",
            "linkedin_url": "https://www.linkedin.com/in/ana",
            "city": "São Paulo",
            "public": True,
            "available": False,
        },
        headers=candidate["headers"],
    )
    assert valid.status_code == 200
    assert valid.json()["is_complete"] is True
    assert valid.json()["available"] is False


def test_search_requires_complete_company(client, candidate_factory):
    candidate_factory()
    response = client.post(
        "/auth/register",
        json={
            "email": "vazia@test.com",
            "password": PASSWORD,
            "role": "empresa",
        },
    )
    headers = {"Authorization": f"Bearer {response.json()['access_token']}"}
    assert client.get("/candidates/search", headers=headers).status_code == 400
    assert (
        client.get(
            "/candidates/search",
            headers={"Authorization": "Bearer invalido"},
        ).status_code
        == 401
    )


def test_search_filters_and_visibility(client, company_factory, candidate_factory):
    company = company_factory()
    candidate_factory(name="Ana Python", skills="python, fastapi")
    candidate_factory(
        email="vue@test.com", name="Bia Vue", skills="vue, javascript", available=False
    )
    candidate_factory(email="privado@test.com", name="Caio Privado", public=False)
    response = client.post(
        "/auth/register",
        json={
            "email": "incompleto@test.com",
            "password": PASSWORD,
            "role": "candidato",
        },
    )
    assert response.status_code == 201

    everyone = client.get("/candidates/search", headers=company["headers"])
    assert everyone.status_code == 200
    names = {c["name"] for c in everyone.json()}
    assert names == {"Ana Python", "Bia Vue"}

    by_skill = client.get(
        "/candidates/search?skill=vue", headers=company["headers"]
    ).json()
    assert [c["name"] for c in by_skill] == ["Bia Vue"]

    by_availability = client.get(
        "/candidates/search?available=true", headers=company["headers"]
    ).json()
    assert [c["name"] for c in by_availability] == ["Ana Python"]

    by_level = client.get(
        "/candidates/search?level=senior", headers=company["headers"]
    ).json()
    assert by_level == []
    assert (
        client.get(
            "/candidates/search?level=invalido", headers=company["headers"]
        ).status_code
        == 400
    )


def test_candidate_cannot_search_professionals(client, candidate_factory):
    candidate = candidate_factory()
    assert (
        client.get(
            "/candidates/search", headers=candidate["headers"]
        ).status_code
        == 403
    )


def test_tutor_and_company_profile_completeness(client, tutor_factory, company_factory):
    tutor = tutor_factory()
    assert tutor["profile"]["is_complete"] is True
    incomplete = client.put(
        "/tutors/me",
        json={"name": "", "area": "", "bio": ""},
        headers=tutor["headers"],
    )
    assert incomplete.json()["is_complete"] is False
    assert (
        client.get("/tutors/me/challenges", headers=tutor["headers"]).status_code
        == 400
    )
    company = company_factory()
    assert company["profile"]["is_complete"] is True
    assert client.get("/companies/me", headers=company["headers"]).status_code == 200