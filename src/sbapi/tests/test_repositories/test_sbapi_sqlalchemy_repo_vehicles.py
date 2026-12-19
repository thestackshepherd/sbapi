from sbapi.core.models import Vehicle
from sbapi.core.repositories import VehicleCrewRepository, VehicleRepository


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


def test_create_update_delete_vehicle(session, vehicle, character):
    from sbapi.core.models import VehicleCrew

    repo = VehicleRepository(session)
    created = repo.create_vehicle("  Spaceball One ", vehicle_type="ship")
    session.commit()
    assert created.id is not None
    assert created.vehicle_name == "Spaceball One"

    updated = repo.update_vehicle_by_id(created.id, description="d")
    session.commit()
    assert updated is created
    assert created.description == "d"
    assert created.vehicle_type == "ship"  # untouched fields are kept
    assert repo.update_vehicle_by_id(9999, description="d") is None

    session.add(VehicleCrew(vehicle_id=vehicle.id, character_id=character.id))
    session.commit()
    assert repo.delete_vehicle_by_id(vehicle.id) is vehicle
    session.commit()
    assert repo.get_vehicle_by_id(vehicle.id) is None
    assert session.query(VehicleCrew).count() == 0  # ON DELETE CASCADE
    assert repo.delete_vehicle_by_id(9999) is None


def test_create_and_get_vehicle_crew(session, vehicle, character):
    repo = VehicleCrewRepository(session)
    crew = repo.create_vehicle_crew(vehicle.id, character.id, crew_role="pilot")
    session.commit()
    assert repo.get_vehicle_crew_by_id(vehicle.id, character.id) is crew
    assert crew.crew_role == "pilot"
    assert repo.get_vehicle_crew_by_id(vehicle.id, 9999) is None


def test_list_vehicle_crew_by_id_paginates(session, vehicle, character):
    repo = VehicleCrewRepository(session)
    other = Vehicle(vehicle_name="Spaceball One")
    session.add(other)
    session.commit()
    second = repo.create_vehicle_crew(other.id, character.id)
    first = repo.create_vehicle_crew(vehicle.id, character.id)
    session.commit()
    assert repo.list_vehicle_crew_by_id() == [first, second]
    assert repo.list_vehicle_crew_by_id(limit=1, offset=1) == [second]


def test_update_vehicle_crew_changes_role(session, vehicle, character):
    repo = VehicleCrewRepository(session)
    crew = repo.create_vehicle_crew(vehicle.id, character.id, crew_role="pilot")
    session.commit()
    updated = repo.update_vehicle_crew_by_id(
        vehicle.id, character.id, crew_role="captain"
    )
    session.commit()
    assert updated is crew
    assert crew.crew_role == "captain"
    assert repo.update_vehicle_crew_by_id(9999, 9999, crew_role="x") is None


def test_delete_vehicle_crew_keeps_vehicle(session, vehicle, character):
    repo = VehicleCrewRepository(session)
    crew = repo.create_vehicle_crew(vehicle.id, character.id)
    session.commit()
    assert repo.delete_vehicle_crew_by_id(vehicle.id, character.id) is crew
    session.commit()
    assert repo.get_vehicle_crew_by_id(vehicle.id, character.id) is None
    assert session.get(Vehicle, vehicle.id) is vehicle
    assert repo.delete_vehicle_crew_by_id(9999, 9999) is None
