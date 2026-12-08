from sbapi.core.models import Vehicle
from sbapi.core.repositories import VehicleRepository


def _add(session, name):
    row = Vehicle(vehicle_name=name)
    session.add(row)
    session.commit()
    return row


def test_get_vehicle_by_id(session, vehicle):
    repo = VehicleRepository(session)
    assert repo.get_vehicle_by_id(vehicle.id) is vehicle
    assert repo.get_vehicle_by_id(9999) is None


def test_get_vehicle_by_name_ignores_case_and_whitespace(session, vehicle):
    repo = VehicleRepository(session)
    assert repo.get_vehicle_by_name("  eagle 5 ") is vehicle
    assert repo.get_vehicle_by_name("Nope") is None


def test_list_vehicle_by_name_and_id_paginate(session, vehicle):
    repo = VehicleRepository(session)
    a = _add(session, "AAA")
    z = _add(session, "ZZZ")
    assert repo.list_vehicle_by_name() == [a, vehicle, z]
    assert repo.list_vehicle_by_name(limit=1, offset=1) == [vehicle]
    assert repo.list_vehicle_by_id() == [vehicle, a, z]
    assert repo.list_vehicle_by_id(limit=2, offset=2) == [z]
    assert repo.list_vehicle_by_id(offset=10) == []
