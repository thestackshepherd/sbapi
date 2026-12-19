"""
HTTP tests for input checks and errors shared by every resource.
"""

import pytest
from sqlalchemy.exc import DataError

from sbapi.rest.main import create_app


@pytest.fixture
def app(db):
    return create_app(db)


@pytest.fixture
def client(app):
    return app.test_client()


def test_health_is_ok(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


@pytest.mark.parametrize(
    "query", ["limit=0", "limit=101", "limit=abc", "offset=-1", "offset=abc"]
)
def test_bad_paging_is_400(client, query):
    response = client.get(f"/api/actors?{query}")
    assert response.status_code == 400
    assert response.get_json()["error"]


@pytest.mark.parametrize(
    "body", [[], "text", {"actor_name": 5}, {"actor_name": None}, {"actor_name": "  "}]
)
def test_bad_post_body_is_400(client, body):
    response = client.post("/api/actors", json=body)
    assert response.status_code == 400
    assert response.get_json()["error"]


@pytest.mark.parametrize("body", [{}, {"actor_name": None}, {"actor_name": " "}])
def test_bad_patch_body_is_400(client, actor, body):
    response = client.patch(f"/api/actors/{actor.id}", json=body)
    assert response.status_code == 400


def test_body_that_is_not_json_is_400(client):
    response = client.post(
        "/api/actors", data="{nope", content_type="application/json"
    )
    assert response.status_code == 400
    assert response.get_json()["error"]


def test_duplicate_is_409(client, actor):
    response = client.post("/api/actors", json={"actor_name": actor.actor_name})
    assert response.status_code == 409
    assert response.get_json()["error"]


def test_link_to_a_missing_row_is_409(client):
    response = client.post(
        "/api/characters", json={"character_name": "Barf", "homeworld_id": 9999}
    )
    assert response.status_code == 409


def test_trivia_about_nothing_is_409(client):
    assert client.post("/api/trivia", json={"trivia_text": "x"}).status_code == 409


def test_value_the_database_cannot_store_is_400(app):
    # SQLite has no range or length checks, so raise what Postgres would.
    @app.get("/raise")
    def raise_data_error():
        raise DataError("stmt", {}, Exception("integer out of range"))

    response = app.test_client().get("/raise")
    assert response.status_code == 400
    assert response.get_json()["error"]


def test_unsupported_method_is_405(client):
    response = client.put("/api/actors", json={})
    assert response.status_code == 405
    assert response.get_json()["error"]
