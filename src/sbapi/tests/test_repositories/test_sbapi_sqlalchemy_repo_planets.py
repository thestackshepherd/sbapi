from sbapi.core.models import Planet
from sbapi.core.repositories import PlanetRepository


def _add(session, name):
    row = Planet(name=name)
    session.add(row)
    session.commit()
    return row


def test_get_planet_by_id(session, planet):
    repo = PlanetRepository(session)
    assert repo.get_planet_by_id(planet.id) is planet
    assert repo.get_planet_by_id(9999) is None


def test_get_planet_by_name_ignores_case_and_whitespace(session, planet):
    repo = PlanetRepository(session)
    assert repo.get_planet_by_name("  druidia ") is planet
    assert repo.get_planet_by_name("Nope") is None


def test_list_planet_by_name_and_id_paginate(session, planet):
    repo = PlanetRepository(session)
    a = _add(session, "AAA")
    z = _add(session, "ZZZ")
    assert repo.list_planet_by_name() == [a, planet, z]
    assert repo.list_planet_by_name(limit=1, offset=1) == [planet]
    assert repo.list_planet_by_id() == [planet, a, z]
    assert repo.list_planet_by_id(limit=2, offset=2) == [z]
    assert repo.list_planet_by_id(offset=10) == []


def test_create_update_delete_planet(session, planet, character):
    repo = PlanetRepository(session)
    created = repo.create_planet("  Spaceball ", planet_type="planet")
    session.commit()
    assert created.id is not None
    assert created.name == "Spaceball"

    updated = repo.update_planet_by_id(created.id, name=" Planet Spaceball ")
    session.commit()
    assert updated is created
    assert created.name == "Planet Spaceball"
    assert created.planet_type == "planet"  # untouched fields are kept
    assert repo.update_planet_by_id(9999, name="x") is None

    character.homeworld_id = planet.id
    session.commit()
    assert repo.delete_planet_by_id(planet.id) is planet
    session.commit()
    session.refresh(character)
    assert repo.get_planet_by_id(planet.id) is None
    assert character.homeworld_id is None  # ON DELETE SET NULL
    assert repo.delete_planet_by_id(9999) is None
