from flask import Blueprint, Response, current_app, jsonify

from sbapi.core.models import Trivia
from sbapi.core.services import TriviaService
from sbapi.rest.controllers.sbapi_controller_helpers import (
    create_body,
    found,
    page_args,
    update_body,
)


def _service() -> TriviaService:
    return TriviaService(current_app.extensions["sbapidb_connection"])


trivia_bp = Blueprint("trivia_entries", __name__, url_prefix="/api/trivia")

TRIVIA_FIELDS = {
    "trivia_kind": str,
    "trivia_text": str,
    "character_id": int,
    "planet_id": int,
    "vehicle_id": int,
    "item_id": int,
    "actor_id": int,
}
TRIVIA_UPDATE_FIELDS = {
    "trivia_kind": str,
    "trivia_text": str,
}


def serialize_trivia(trivia: Trivia) -> dict:
    return {
        "id": trivia.id,
        "trivia_kind": trivia.trivia_kind,
        "trivia_text": trivia.trivia_text,
        "character_id": trivia.character_id,
        "planet_id": trivia.planet_id,
        "vehicle_id": trivia.vehicle_id,
        "item_id": trivia.item_id,
        "actor_id": trivia.actor_id,
    }


@trivia_bp.get("")
def list_trivia_entries() -> Response:
    rows = _service().list_trivia_entries(**page_args())
    return jsonify([serialize_trivia(row) for row in rows])


@trivia_bp.get("/<int:trivia_id>")
def get_trivia(trivia_id: int) -> Response:
    return jsonify(serialize_trivia(found(_service().get_trivia(trivia_id))))


@trivia_bp.post("")
def create_trivia() -> tuple[Response, int]:
    body = create_body(TRIVIA_FIELDS, required=("trivia_text",))
    return jsonify(serialize_trivia(_service().create_trivia(**body))), 201


@trivia_bp.patch("/<int:trivia_id>")
def update_trivia(trivia_id: int) -> Response:
    changes = update_body(TRIVIA_UPDATE_FIELDS)
    return jsonify(serialize_trivia(found(_service().update_trivia(trivia_id, **changes))))


@trivia_bp.delete("/<int:trivia_id>")
def delete_trivia(trivia_id: int) -> tuple[str, int]:
    found(_service().delete_trivia(trivia_id))
    return "", 204
