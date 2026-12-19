"""
CRUD tests every service must pass, run once per table.

Rows are read after the service has closed its session, because that is how the
controllers use them.
"""

from typing import NamedTuple

import pytest

from sbapi.core import services


class Case(NamedTuple):
    service: str  # service class name
    one: str  # method suffix for a single row, e.g. get_actor
    many: str  # method suffix for a page of rows, e.g. list_actors
    fields: dict  # fields to create a row with
    changes: dict  # fields to update on that row
    key: tuple = ("id",)  # primary key columns


# Ids of 1 point at the character, actor and vehicle fixtures.
CASES = [
    Case("ActorService", "actor", "actors",
         {"actor_name": "Rick Moranis"}, {"actor_name": "Mel Brooks"}),
    Case("CharacterService", "character", "characters",
         {"character_name": "Barf", "species": "Mog"}, {"full_name": "Barfolomew"}),
    Case("PlanetService", "planet", "planets",
         {"name": "Druidia"}, {"planet_type": "planet"}),
    Case("VehicleService", "vehicle", "vehicles",
         {"vehicle_name": "Spaceball One"}, {"vehicle_type": "spaceship"}),
    Case("ItemService", "item", "items",
         {"item_name": "The Schwartz", "item_type": "other"}, {"item_type": "artifact"}),
    Case("QuoteService", "quote", "quotes",
         {"quote_text": "May the Schwartz be with you"}, {"character_id": 1}),
    Case("TriviaService", "trivia", "trivia_entries",
         {"trivia_text": "a note", "character_id": 1}, {"trivia_text": "an edit"}),
    Case("CitationService", "citation", "citations",
         {"citation_number": 1, "source_text": "Film credits", "actor_id": 1},
         {"source_text": "Film script"}),
    Case("ActorService", "character_actor", "character_actors",
         {"character_id": 1, "actor_id": 1}, {"credit_type": "live_action"}),
    Case("VehicleService", "vehicle_crew", "vehicle_crews",
         {"vehicle_id": 1, "character_id": 1}, {"crew_role": "pilot"},
         ("vehicle_id", "character_id")),
]


@pytest.fixture(params=CASES, ids=lambda case: case.many)
def case(request):
    return request.param


@pytest.fixture
def service(case, db, character, actor, vehicle):
    return getattr(services, case.service)(db)


def _key(case, row):
    return tuple(getattr(row, column) for column in case.key)


def _has(row, fields):
    return all(getattr(row, name) == value for name, value in fields.items())


def test_create_returns_the_saved_row(case, service):
    created = getattr(service, f"create_{case.one}")(**case.fields)
    assert _has(created, case.fields)
    assert None not in _key(case, created)


def test_get_returns_the_row(case, service):
    created = getattr(service, f"create_{case.one}")(**case.fields)
    found = getattr(service, f"get_{case.one}")(*_key(case, created))
    assert _has(found, case.fields)


def test_get_returns_none_when_missing(case, service):
    missing = [9999] * len(case.key)
    assert getattr(service, f"get_{case.one}")(*missing) is None


def test_list_includes_the_row_and_pages(case, service):
    created = getattr(service, f"create_{case.one}")(**case.fields)
    list_rows = getattr(service, f"list_{case.many}")
    assert _key(case, created) in [_key(case, row) for row in list_rows()]
    assert len(list_rows(limit=1)) == 1
    assert list_rows(limit=10, offset=100) == []


def test_update_saves_the_changes(case, service):
    created = getattr(service, f"create_{case.one}")(**case.fields)
    key = _key(case, created)
    updated = getattr(service, f"update_{case.one}")(*key, **case.changes)
    expected = case.fields | case.changes
    assert _has(updated, expected)
    assert _has(getattr(service, f"get_{case.one}")(*key), expected)


def test_update_returns_none_when_missing(case, service):
    missing = [9999] * len(case.key)
    assert getattr(service, f"update_{case.one}")(*missing, **case.changes) is None


def test_delete_removes_the_row(case, service):
    created = getattr(service, f"create_{case.one}")(**case.fields)
    key = _key(case, created)
    assert _key(case, getattr(service, f"delete_{case.one}")(*key)) == key
    assert getattr(service, f"get_{case.one}")(*key) is None


def test_delete_returns_none_when_missing(case, service):
    missing = [9999] * len(case.key)
    assert getattr(service, f"delete_{case.one}")(*missing) is None
