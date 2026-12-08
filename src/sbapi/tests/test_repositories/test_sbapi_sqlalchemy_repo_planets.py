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
