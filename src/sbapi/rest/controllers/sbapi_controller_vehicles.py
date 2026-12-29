from flask import Blueprint, Response, current_app, jsonify

from sbapi.core.models import Vehicle, VehicleCrew
from sbapi.core.services import VehicleService
from sbapi.rest.controllers.sbapi_controller_helpers import (
    create_body,
    found,
    page_args,
    update_body,
)


def _service() -> VehicleService:
    return VehicleService(current_app.extensions["sbapidb_connection"])


vehicles_bp = Blueprint("vehicles", __name__, url_prefix="/api/vehicles")

VEHICLE_FIELDS = {
    "vehicle_name": str,
    "vehicle_type": str,
    "description": str,
    "parody_of": str,
    "image_url": str,
    "source_url": str,
}


def serialize_vehicle(vehicle: Vehicle) -> dict:
    return {
        "id": vehicle.id,
        "vehicle_name": vehicle.vehicle_name,
        "vehicle_type": vehicle.vehicle_type,
        "description": vehicle.description,
        "parody_of": vehicle.parody_of,
        "image_url": vehicle.image_url,
        "source_url": vehicle.source_url,
        "last_updated": vehicle.last_updated.isoformat()
        if vehicle.last_updated
        else None,
    }


@vehicles_bp.get("")
def list_vehicles() -> Response:
    rows = _service().list_vehicles(**page_args())
    return jsonify([serialize_vehicle(row) for row in rows])


@vehicles_bp.get("/<int:vehicle_id>")
def get_vehicle(vehicle_id: int) -> Response:
    return jsonify(serialize_vehicle(found(_service().get_vehicle(vehicle_id))))


@vehicles_bp.post("")
def create_vehicle() -> tuple[Response, int]:
    body = create_body(VEHICLE_FIELDS, required=("vehicle_name",))
    return jsonify(serialize_vehicle(_service().create_vehicle(**body))), 201


@vehicles_bp.patch("/<int:vehicle_id>")
def update_vehicle(vehicle_id: int) -> Response:
    changes = update_body(VEHICLE_FIELDS)
    return jsonify(serialize_vehicle(found(_service().update_vehicle(vehicle_id, **changes))))


@vehicles_bp.delete("/<int:vehicle_id>")
def delete_vehicle(vehicle_id: int) -> tuple[str, int]:
    found(_service().delete_vehicle(vehicle_id))
    return "", 204


vehicle_crew_bp = Blueprint("vehicle_crews", __name__, url_prefix="/api/vehicle-crew")

VEHICLE_CREW_FIELDS = {
    "vehicle_id": int,
    "character_id": int,
    "crew_role": str,
}
VEHICLE_CREW_UPDATE_FIELDS = {
    "crew_role": str,
}


def serialize_vehicle_crew(vehicle_crew: VehicleCrew) -> dict:
    return {
        "vehicle_id": vehicle_crew.vehicle_id,
        "character_id": vehicle_crew.character_id,
        "crew_role": vehicle_crew.crew_role,
    }


@vehicle_crew_bp.get("")
def list_vehicle_crews() -> Response:
    rows = _service().list_vehicle_crews(**page_args())
    return jsonify([serialize_vehicle_crew(row) for row in rows])


@vehicle_crew_bp.get("/<int:vehicle_id>/<int:character_id>")
def get_vehicle_crew(vehicle_id: int, character_id: int) -> Response:
    return jsonify(serialize_vehicle_crew(found(_service().get_vehicle_crew(vehicle_id, character_id))))


@vehicle_crew_bp.post("")
def create_vehicle_crew() -> tuple[Response, int]:
    body = create_body(VEHICLE_CREW_FIELDS, required=("vehicle_id", "character_id"))
    return jsonify(serialize_vehicle_crew(_service().create_vehicle_crew(**body))), 201


@vehicle_crew_bp.patch("/<int:vehicle_id>/<int:character_id>")
def update_vehicle_crew(vehicle_id: int, character_id: int) -> Response:
    changes = update_body(VEHICLE_CREW_UPDATE_FIELDS)
    return jsonify(serialize_vehicle_crew(found(_service().update_vehicle_crew(vehicle_id, character_id, **changes))))


@vehicle_crew_bp.delete("/<int:vehicle_id>/<int:character_id>")
def delete_vehicle_crew(vehicle_id: int, character_id: int) -> tuple[str, int]:
    found(_service().delete_vehicle_crew(vehicle_id, character_id))
    return "", 204
