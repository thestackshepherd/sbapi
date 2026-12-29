from flask import Blueprint, Response, current_app, jsonify

from sbapi.core.models import Planet
from sbapi.core.services import PlanetService
from sbapi.rest.controllers.sbapi_controller_helpers import (
    create_body,
    found,
    page_args,
    update_body,
)


def _service() -> PlanetService:
    return PlanetService(current_app.extensions["sbapidb_connection"])


planets_bp = Blueprint("planets", __name__, url_prefix="/api/planets")

PLANET_FIELDS = {
    "name": str,
    "ruler_id": str,
    "planet_type": str,
    "description": str,
    "government": str,
    "capital": str,
    "parody_of": str,
}


def serialize_planet(planet: Planet) -> dict:
    return {
        "id": planet.id,
        "name": planet.name,
        "ruler_id": planet.ruler_id,
        "planet_type": planet.planet_type,
        "description": planet.description,
        "government": planet.government,
        "capital": planet.capital,
        "parody_of": planet.parody_of,
        "last_updated": planet.last_updated.isoformat()
        if planet.last_updated
        else None,
    }


@planets_bp.get("")
def list_planets() -> Response:
    rows = _service().list_planets(**page_args())
    return jsonify([serialize_planet(row) for row in rows])


@planets_bp.get("/<int:planet_id>")
def get_planet(planet_id: int) -> Response:
    return jsonify(serialize_planet(found(_service().get_planet(planet_id))))


@planets_bp.post("")
def create_planet() -> tuple[Response, int]:
    body = create_body(PLANET_FIELDS, required=("name",))
    return jsonify(serialize_planet(_service().create_planet(**body))), 201


@planets_bp.patch("/<int:planet_id>")
def update_planet(planet_id: int) -> Response:
    changes = update_body(PLANET_FIELDS)
    return jsonify(serialize_planet(found(_service().update_planet(planet_id, **changes))))


@planets_bp.delete("/<int:planet_id>")
def delete_planet(planet_id: int) -> tuple[str, int]:
    found(_service().delete_planet(planet_id))
    return "", 204
