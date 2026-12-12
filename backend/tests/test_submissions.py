"""Testes de submissão, avaliação, feedback e progressão (RF-004/005/011, RN-002/003/004/008)."""

from conftest import create_challenge


def _submit(client, headers, challenge_id, repo="https://github.com/ana/desafio"):
    return client.post(
        f"/challenges/{challenge_id}/submissions",
        json={"repo_url": repo, "notes": "Primeira tentativa"},
        headers=headers,
    )


def _evaluate(client, headers, submission_id, verdict="approved"):
    return client.post(
        f"/submissions/{submission_id}/evaluation",
        json={"verdict": verdict, "feedback": "Bom trabalho, código organizado."},
        headers=headers,
    )


def test_submission_requires_complete_candidate(client, tutor_factory):
    tutor = tutor_factory()
    challenge = create_challenge(client, tutor["headers"])
    response = client.post(
        "/auth/register",
        json={
            "email": "semperfil@test.com",
            "password": "senha12345",
            "role": "candidato",
        },
    )
    headers = {"Authorization": f"Bearer {response.json()['access_token']}"}
    assert _submit(client, headers, challenge["id"]).status_code == 400


def test_candidate_cannot_submit_above_level(client, tutor_factory, candidate_factory):
    tutor = tutor_factory()
    candidate = candidate_factory()
    challenge = create_challenge(client, tutor["headers"], level="junior")
    assert _submit(client, candidate["headers"], challenge["id"]).status_code == 403


def test_submission_attempts_and_pending_conflict(
    client, tutor_factory, candidate_factory
):
    tutor = tutor_factory()
    candidate = candidate_factory()
    challenge = create_challenge(client, tutor["headers"])
    first = _submit(client, candidate["headers"], challenge["id"])
    assert first.status_code == 201
    assert first.json()["attempt"] == 1
    assert first.json()["status"] == "pending"
    assert (
        _submit(client, candidate["headers"], challenge["id"]).status_code == 409
    )
    _evaluate(client, tutor["headers"], first.json()["id"], verdict="rejected")
    second = _submit(client, candidate["headers"], challenge["id"])
    assert second.status_code == 201
    assert second.json()["attempt"] == 2


def test_invalid_repo_url_rejected(client, tutor_factory, candidate_factory):
    tutor = tutor_factory()
    candidate = candidate_factory()
    challenge = create_challenge(client, tutor["headers"])
    response = client.post(
        f"/challenges/{challenge['id']}/submissions",
        json={"repo_url": "nao-e-url"},
        headers=candidate["headers"],
    )
    assert response.status_code == 422


def test_tutor_sees_pending_and_candidate_cannot_list(
    client, tutor_factory, candidate_factory
):
    tutor = tutor_factory()
    candidate = candidate_factory()
    challenge = create_challenge(client, tutor["headers"])
    _submit(client, candidate["headers"], challenge["id"])
    pending = client.get("/submissions/pending", headers=tutor["headers"])
    assert pending.status_code == 200
    assert pending.json()[0]["candidate_name"] == "Ana Silva"
    assert (
        client.get("/submissions/pending", headers=candidate["headers"]).status_code
        == 403
    )


def test_evaluation_requires_feedback_and_updates_status(
    client, tutor_factory, candidate_factory
):
    tutor = tutor_factory()
    candidate = candidate_factory()
    challenge = create_challenge(client, tutor["headers"])
    submission = _submit(client, candidate["headers"], challenge["id"]).json()
    no_feedback = client.post(
        f"/submissions/{submission['id']}/evaluation",
        json={"verdict": "approved", "feedback": "curto"},
        headers=tutor["headers"],
    )
    assert no_feedback.status_code == 422
    evaluated = _evaluate(client, tutor["headers"], submission["id"])
    assert evaluated.status_code == 201
    body = evaluated.json()
    assert body["status"] == "approved"
    assert body["evaluation"]["feedback"].startswith("Bom trabalho")
    assert (
        _evaluate(client, tutor["headers"], submission["id"]).status_code == 409
    )
    mine = client.get("/candidates/me/submissions", headers=candidate["headers"])
    assert mine.json()[0]["evaluation"]["verdict"] == "approved"


def test_submission_detail_access_control(client, tutor_factory, candidate_factory):
    tutor = tutor_factory()
    candidate = candidate_factory()
    other = candidate_factory(email="outra@test.com")
    challenge = create_challenge(client, tutor["headers"])
    submission = _submit(client, candidate["headers"], challenge["id"]).json()
    assert (
        client.get(
            f"/submissions/{submission['id']}", headers=candidate["headers"]
        ).status_code
        == 200
    )
    assert (
        client.get(
            f"/submissions/{submission['id']}", headers=other["headers"]
        ).status_code
        == 403
    )
    assert (
        client.get(
            f"/submissions/{submission['id']}", headers=tutor["headers"]
        ).status_code
        == 200
    )
    assert client.get("/submissions/999", headers=tutor["headers"]).status_code == 404


def test_notifications_flow(client, tutor_factory, candidate_factory):
    tutor = tutor_factory()
    candidate = candidate_factory()
    challenge = create_challenge(client, tutor["headers"])
    submission = _submit(client, candidate["headers"], challenge["id"]).json()
    tutor_notifications = client.get(
        "/notifications", headers=tutor["headers"]
    )
    assert tutor_notifications.status_code == 200
    assert "Nova submissão" in tutor_notifications.json()[0]["message"]
    _evaluate(client, tutor["headers"], submission["id"])
    candidate_notifications = client.get(
        "/notifications", headers=candidate["headers"]
    ).json()
    assert "avaliado" in candidate_notifications[0]["message"]
    assert candidate_notifications[0]["read"] is False
    assert (
        client.post(
            "/notifications/read", headers=candidate["headers"]
        ).status_code
        == 200
    )
    assert (
        client.get(
            "/notifications", headers=candidate["headers"]
        ).json()[0]["read"]
        is True
    )


def test_public_profile_shows_history_and_hides_email(
    client, tutor_factory, candidate_factory
):
    tutor = tutor_factory()
    candidate = candidate_factory(linkedin_url="https://www.linkedin.com/in/ana")
    challenge = create_challenge(client, tutor["headers"])
    submission = _submit(client, candidate["headers"], challenge["id"]).json()
    _evaluate(client, tutor["headers"], submission["id"])
    public = client.get(f"/candidates/{candidate['id']}/public")
    assert public.status_code == 200
    body = public.json()
    assert body["name"] == "Ana Silva"
    assert body["skills"] == ["python", "fastapi", "sql"]
    assert body["history"][0]["status"] == "approved"
    assert body["history"][0]["feedback"].startswith("Bom trabalho")
    assert "email" not in body


def test_private_profile_not_public(client, candidate_factory):
    candidate = candidate_factory(public=False)
    assert client.get(f"/candidates/{candidate['id']}/public").status_code == 404
    assert client.get("/candidates/999/public").status_code == 404


def test_promotion_requires_two_approvals_and_promotes(
    client, tutor_factory, candidate_factory
):
    tutor = tutor_factory()
    candidate = candidate_factory()
    first = create_challenge(client, tutor["headers"], title="Desafio 1")
    second = create_challenge(client, tutor["headers"], title="Desafio 2")
    assert (
        client.post(
            f"/candidates/{candidate['id']}/promote", headers=tutor["headers"]
        ).status_code
        == 400
    )
    for challenge in (first, second):
        submission = _submit(client, candidate["headers"], challenge["id"]).json()
        _evaluate(client, tutor["headers"], submission["id"])
    promoted = client.post(
        f"/candidates/{candidate['id']}/promote", headers=tutor["headers"]
    )
    assert promoted.status_code == 200
    assert promoted.json() == {
        "candidate_id": candidate["id"],
        "previous_level": "iniciante",
        "new_level": "junior",
    }
    assert (
        client.get("/candidates/me", headers=candidate["headers"]).json()["level"]
        == "junior"
    )
    assert (
        client.post(
            "/candidates/999/promote", headers=tutor["headers"]
        ).status_code
        == 404
    )