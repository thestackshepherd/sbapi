from flask import Blueprint, Response, current_app, jsonify

from sbapi.core.models import Actor, CharacterActor
from sbapi.core.services import ActorService
from sbapi.rest.controllers.sbapi_controller_helpers import (
    create_body,
    found,
    page_args,
    update_body,
)


def _service() -> ActorService:
    return ActorService(current_app.extensions["sbapidb_connection"])


actors_bp = Blueprint("actors", __name__, url_prefix="/api/actors")

ACTOR_FIELDS = {
    "actor_name": str,
}


def serialize_actor(actor: Actor) -> dict:
    return {
        "id": actor.id,
        "actor_name": actor.actor_name,
        "last_updated": actor.last_updated.isoformat()
        if actor.last_updated
        else None,
    }


@actors_bp.get("")
def list_actors() -> Response:
    rows = _service().list_actors(**page_args())
    return jsonify([serialize_actor(row) for row in rows])


@actors_bp.get("/<int:actor_id>")
def get_actor(actor_id: int) -> Response:
    return jsonify(serialize_actor(found(_service().get_actor(actor_id))))


@actors_bp.post("")
def create_actor() -> tuple[Response, int]:
    body = create_body(ACTOR_FIELDS, required=("actor_name",))
    return jsonify(serialize_actor(_service().create_actor(**body))), 201


@actors_bp.patch("/<int:actor_id>")
def update_actor(actor_id: int) -> Response:
    changes = update_body(ACTOR_FIELDS)
    return jsonify(serialize_actor(found(_service().update_actor(actor_id, **changes))))


@actors_bp.delete("/<int:actor_id>")
def delete_actor(actor_id: int) -> tuple[str, int]:
    found(_service().delete_actor(actor_id))
    return "", 204


character_actors_bp = Blueprint("character_actors", __name__, url_prefix="/api/character-actors")

CHARACTER_ACTOR_FIELDS = {
    "character_id": int,
    "actor_id": int,
    "credit_type": str,
    "notes": str,
}
CHARACTER_ACTOR_UPDATE_FIELDS = {
    "credit_type": str,
    "notes": str,
}


def serialize_character_actor(character_actor: CharacterActor) -> dict:
    return {
        "id": character_actor.id,
        "character_id": character_actor.character_id,
        "actor_id": character_actor.actor_id,
        "credit_type": character_actor.credit_type,
        "notes": character_actor.notes,
    }


@character_actors_bp.get("")
def list_character_actors() -> Response:
    rows = _service().list_character_actors(**page_args())
    return jsonify([serialize_character_actor(row) for row in rows])


@character_actors_bp.get("/<int:character_actor_id>")
def get_character_actor(character_actor_id: int) -> Response:
    return jsonify(serialize_character_actor(found(_service().get_character_actor(character_actor_id))))


@character_actors_bp.post("")
def create_character_actor() -> tuple[Response, int]:
    body = create_body(CHARACTER_ACTOR_FIELDS, required=("character_id", "actor_id"))
    return jsonify(serialize_character_actor(_service().create_character_actor(**body))), 201


@character_actors_bp.patch("/<int:character_actor_id>")
def update_character_actor(character_actor_id: int) -> Response:
    changes = update_body(CHARACTER_ACTOR_UPDATE_FIELDS)
    return jsonify(serialize_character_actor(found(_service().update_character_actor(character_actor_id, **changes))))


@character_actors_bp.delete("/<int:character_actor_id>")
def delete_character_actor(character_actor_id: int) -> tuple[str, int]:
    found(_service().delete_character_actor(character_actor_id))
    return "", 204
