"""
HTTP tests every REST resource must pass, run once per table.
"""

from typing import NamedTuple

import pytest

from sbapi.rest.main import create_app


class Case(NamedTuple):
    path: str
    body: dict  # valid POST body
    changes: dict  # valid PATCH body
    columns: set  # every key in the JSON response
    required: str  # a field POST can't do without
    key: tuple = ("id",)  # primary key columns, in URL order


# Ids of 1 point at the character, actor and vehicle fixtures.
CASES = [
    Case("/api/actors", {"actor_name": "Rick Moranis"}, {"actor_name": "Mel Brooks"},
         {"id", "actor_name", "last_updated"}, "actor_name"),
    Case("/api/characters", {"character_name": "Barf", "species": "Mog"},
         {"full_name": "Barfolomew"},
         {"id", "character_name", "full_name", "species", "gender", "character_role",
          "parody_of", "homeworld_id", "image_url", "source_url", "last_updated"},
         "character_name"),
    Case("/api/planets", {"name": "Druidia"}, {"planet_type": "planet"},
         {"id", "name", "ruler_id", "planet_type", "description", "government",
          "capital", "parody_of", "last_updated"}, "name"),
    Case("/api/vehicles", {"vehicle_name": "Spaceball One"},
         {"vehicle_type": "spaceship"},
         {"id", "vehicle_name", "vehicle_type", "description", "parody_of",
          "image_url", "source_url", "last_updated"}, "vehicle_name"),
    Case("/api/items", {"item_name": "The Schwartz", "item_type": "other"},
         {"item_type": "artifact"},
         {"id", "item_name", "item_type", "description", "parody_of",
          "owner_character_id", "image_url", "source_url", "last_updated"},
         "item_type"),
    Case("/api/quotes", {"quote_text": "May the Schwartz be with you"},
         {"character_id": 1},
         {"id", "quote_text", "character_id", "source_url", "last_updated"},
         "quote_text"),
    Case("/api/trivia", {"trivia_text": "a note", "character_id": 1},
         {"trivia_text": "an edit"},
         {"id", "trivia_kind", "trivia_text", "character_id", "planet_id",
          "vehicle_id", "item_id", "actor_id"}, "trivia_text"),
    Case("/api/citations",
         {"citation_number": 1, "source_text": "Film credits", "actor_id": 1},
         {"source_text": "Film script"},
         {"id", "citation_number", "source_text", "source_url", "character_id",
          "planet_id", "vehicle_id", "item_id", "actor_id", "quote_id"},
         "citation_number"),
    Case("/api/character-actors", {"character_id": 1, "actor_id": 1},
         {"credit_type": "live_action"},
         {"id", "character_id", "actor_id", "credit_type", "notes"}, "actor_id"),
    Case("/api/vehicle-crew", {"vehicle_id": 1, "character_id": 1},
         {"crew_role": "pilot"},
         {"vehicle_id", "character_id", "crew_role"}, "character_id",
         ("vehicle_id", "character_id")),
]


@pytest.fixture(params=CASES, ids=lambda case: case.path.removeprefix("/api/"))
def case(request):
    return request.param


@pytest.fixture
def client(db, character, actor, vehicle):
    return create_app(db).test_client()


def _url(case, row):
    return "/".join([case.path, *(str(row[column]) for column in case.key)])


def _missing_url(case):
    return "/".join([case.path, *(["9999"] * len(case.key))])


def _post(client, case):
    response = client.post(case.path, json=case.body)
    assert response.status_code == 201, response.get_data(as_text=True)
    return response.get_json()


def _assert_error(response, status):
    assert response.status_code == status
    assert response.get_json()["error"]


def test_post_creates_the_row(client, case):
    row = _post(client, case)
    assert set(row) == case.columns
    assert row.items() >= case.body.items()


def test_get_returns_the_row(client, case):
    row = _post(client, case)
    response = client.get(_url(case, row))
    assert response.status_code == 200
    assert response.get_json() == row


def test_get_list_includes_the_row(client, case):
    row = _post(client, case)
    response = client.get(case.path)
    assert response.status_code == 200
    assert row in response.get_json()


def test_get_list_pages(client, case):
    _post(client, case)
    assert len(client.get(f"{case.path}?limit=1").get_json()) == 1
    assert client.get(f"{case.path}?offset=100").get_json() == []


def test_patch_changes_only_the_sent_fields(client, case):
    row = _post(client, case)
    response = client.patch(_url(case, row), json=case.changes)
    assert response.status_code == 200
    assert response.get_json() == row | case.changes
    assert client.get(_url(case, row)).get_json() == row | case.changes


def test_delete_removes_the_row(client, case):
    row = _post(client, case)
    response = client.delete(_url(case, row))
    assert response.status_code == 204
    assert response.data == b""
    _assert_error(client.get(_url(case, row)), 404)


def test_missing_row_is_404(client, case):
    _assert_error(client.get(_missing_url(case)), 404)
    _assert_error(client.patch(_missing_url(case), json=case.changes), 404)
    _assert_error(client.delete(_missing_url(case)), 404)


def test_post_without_a_required_field_is_400(client, case):
    body = {k: v for k, v in case.body.items() if k != case.required}
    _assert_error(client.post(case.path, json=body), 400)


def test_unknown_field_is_400(client, case):
    _assert_error(client.post(case.path, json=case.body | {"nope": 1}), 400)
