"""Testes de vagas e candidaturas (RF-009/010, RN-007/009)."""

from conftest import PASSWORD

JOB_PAYLOAD = {
    "title": "Desenvolvedor(a) Python Júnior",
    "description": "Vaga para API com FastAPI e testes",
    "desired_level": "junior",
    "work_model": "remoto",
    "location": "Remoto",
}


def _create_job(client, headers, **overrides):
    payload = {**JOB_PAYLOAD, **overrides}
    response = client.post("/jobs", json=payload, headers=headers)
    assert response.status_code == 201, response.text
    return response.json()


def test_company_must_be_complete_to_publish(client):
    response = client.post(
        "/auth/register",
        json={
            "email": "vazia@test.com",
            "password": PASSWORD,
            "role": "empresa",
        },
    )
    headers = {"Authorization": f"Bearer {response.json()['access_token']}"}
    assert client.post("/jobs", json=JOB_PAYLOAD, headers=headers).status_code == 400


def test_public_job_listing_and_filters(client, company_factory):
    company = company_factory()
    _create_job(client, company["headers"])
    _create_job(
        client,
        company["headers"],
        title="Vue Pleno Presencial",
        desired_level="pleno",
        work_model="presencial",
    )
    jobs = client.get("/jobs").json()
    assert len(jobs) == 2
    assert jobs[0]["company_name"] == "ACME Tech"
    remote = client.get("/jobs?work_model=remoto").json()
    assert [job["title"] for job in remote] == [JOB_PAYLOAD["title"]]
    pleno = client.get("/jobs?level=pleno").json()
    assert [job["title"] for job in pleno] == ["Vue Pleno Presencial"]
    assert client.get("/jobs?level=invalido").status_code == 400
    assert client.get(f"/jobs/{jobs[0]['id']}").status_code == 200
    assert client.get("/jobs/999").status_code == 404


def test_only_owner_can_close_job(client, company_factory):
    company = company_factory()
    other = company_factory(email="outra@test.com")
    job = _create_job(client, company["headers"])
    assert (
        client.patch(
            f"/jobs/{job['id']}", json={"status": "closed"}, headers=other["headers"]
        ).status_code
        == 403
    )
    closed = client.patch(
        f"/jobs/{job['id']}", json={"status": "closed"}, headers=company["headers"]
    )
    assert closed.status_code == 200
    assert closed.json()["status"] == "closed"
    assert client.get("/jobs").json() == []
    assert client.get(f"/jobs/{job['id']}").status_code == 404
    assert (
        client.patch(
            "/jobs/999", json={"status": "closed"}, headers=company["headers"]
        ).status_code
        == 404
    )


def test_application_flow_and_uniqueness(client, company_factory, candidate_factory):
    company = company_factory()
    candidate = candidate_factory()
    job = _create_job(client, company["headers"])
    applied = client.post(
        f"/jobs/{job['id']}/applications",
        json={"message": "Tenho experiência com APIs"},
        headers=candidate["headers"],
    )
    assert applied.status_code == 201
    assert applied.json()["candidate_name"] == "Ana Silva"
    assert (
        client.post(
            f"/jobs/{job['id']}/applications",
            json={"message": "De novo"},
            headers=candidate["headers"],
        ).status_code
        == 409
    )
    mine = client.get("/candidates/me/applications", headers=candidate["headers"])
    assert [a["job_title"] for a in mine.json()] == [JOB_PAYLOAD["title"]]
    company_view = client.get(
        f"/jobs/{job['id']}/applications", headers=company["headers"]
    )
    assert company_view.status_code == 200
    assert company_view.json()[0]["message"] == "Tenho experiência com APIs"
    notifications = client.get(
        "/notifications", headers=company["headers"]
    ).json()
    assert "se candidatou" in notifications[0]["message"]


def test_application_blocked_for_closed_job_and_other_company(
    client, company_factory, candidate_factory
):
    company = company_factory()
    other = company_factory(email="outra@test.com")
    candidate = candidate_factory()
    job = _create_job(client, company["headers"])
    client.patch(
        f"/jobs/{job['id']}", json={"status": "closed"}, headers=company["headers"]
    )
    assert (
        client.post(
            f"/jobs/{job['id']}/applications",
            json={"message": ""},
            headers=candidate["headers"],
        ).status_code
        == 404
    )
    assert (
        client.get(
            f"/jobs/{job['id']}/applications", headers=other["headers"]
        ).status_code
        == 403
    )
    assert (
        client.post(
            "/jobs/999/applications",
            json={"message": ""},
            headers=candidate["headers"],
        ).status_code
        == 404
    )


def test_application_requires_complete_candidate(client, company_factory):
    company = company_factory()
    job = _create_job(client, company["headers"])
    response = client.post(
        "/auth/register",
        json={
            "email": "semperfil@test.com",
            "password": PASSWORD,
            "role": "candidato",
        },
    )
    headers = {"Authorization": f"Bearer {response.json()['access_token']}"}
    assert (
        client.post(
            f"/jobs/{job['id']}/applications",
            json={"message": ""},
            headers=headers,
        ).status_code
        == 400
    )