"""Testes de tutores e desafios por nível (RF-002, RF-003, RN-005)."""

from conftest import create_challenge


def test_tutor_must_complete_profile_to_create_challenge(client):
    response = client.post(
        "/auth/register",
        json={"email": "incompleto@test.com", "password": "senha12345", "role": "tutor"},
    )
    headers = {"Authorization": f"Bearer {response.json()['access_token']}"}
    payload = {
        "title": "Desafio",
        "description": "Descrição do desafio",
        "level": "iniciante",
        "criteria": "Critérios de avaliação",
        "suggested_days": 5,
    }
    assert client.post("/challenges", json=payload, headers=headers).status_code == 400


def test_tutor_creates_and_lists_challenges(client, tutor_factory):
    tutor = tutor_factory()
    challenge = create_challenge(client, tutor["headers"])
    assert challenge["level"] == "iniciante"
    mine = client.get("/tutors/me/challenges", headers=tutor["headers"])
    assert mine.status_code == 200
    assert [c["id"] for c in mine.json()] == [challenge["id"]]


def test_public_list_filters_by_level_and_active(client, tutor_factory):
    tutor = tutor_factory()
    create_challenge(client, tutor["headers"], title="Iniciante")
    junior = create_challenge(
        client, tutor["headers"], title="Júnior", level="junior"
    )
    client.patch(
        f"/challenges/{junior['id']}",
        json={"active": False},
        headers=tutor["headers"],
    )
    titles = [c["title"] for c in client.get("/challenges").json()]
    assert titles == ["Iniciante"]
    all_titles = [
        c["title"] for c in client.get("/challenges?active_only=false").json()
    ]
    assert set(all_titles) == {"Iniciante", "Júnior"}
    by_level = client.get("/challenges?level=junior&active_only=false").json()
    assert [c["title"] for c in by_level] == ["Júnior"]
    assert client.get("/challenges?level=pleno").json() == []
    assert client.get("/challenges?level=invalido").status_code == 400


def test_only_author_can_patch_and_get_missing(client, tutor_factory):
    author = tutor_factory()
    other = tutor_factory(email="outro@test.com")
    challenge = create_challenge(client, author["headers"])
    response = client.patch(
        f"/challenges/{challenge['id']}",
        json={"active": False},
        headers=other["headers"],
    )
    assert response.status_code == 403
    assert client.get("/challenges/999").status_code == 404
    assert client.get(f"/challenges/{challenge['id']}").status_code == 200