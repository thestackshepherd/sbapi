from flask import Blueprint, Response, current_app, jsonify

from sbapi.core.models import Character
from sbapi.core.services import CharacterService
from sbapi.rest.controllers.sbapi_controller_helpers import (
    create_body,
    found,
    page_args,
    update_body,
)


def _service() -> CharacterService:
    return CharacterService(current_app.extensions["sbapidb_connection"])


characters_bp = Blueprint("characters", __name__, url_prefix="/api/characters")

CHARACTER_FIELDS = {
    "character_name": str,
    "full_name": str,
    "species": str,
    "gender": str,
    "character_role": str,
    "parody_of": str,
    "homeworld_id": int,
    "image_url": str,
    "source_url": str,
}


def serialize_character(character: Character) -> dict:
    return {
        "id": character.id,
        "character_name": character.character_name,
        "full_name": character.full_name,
        "species": character.species,
        "gender": character.gender,
        "character_role": character.character_role,
        "parody_of": character.parody_of,
        "homeworld_id": character.homeworld_id,
        "image_url": character.image_url,
        "source_url": character.source_url,
        "last_updated": character.last_updated.isoformat()
        if character.last_updated
        else None,
    }


@characters_bp.get("")
def list_characters() -> Response:
    rows = _service().list_characters(**page_args())
    return jsonify([serialize_character(row) for row in rows])


@characters_bp.get("/<int:character_id>")
def get_character(character_id: int) -> Response:
    return jsonify(serialize_character(found(_service().get_character(character_id))))


@characters_bp.post("")
def create_character() -> tuple[Response, int]:
    body = create_body(CHARACTER_FIELDS, required=("character_name",))
    return jsonify(serialize_character(_service().create_character(**body))), 201


@characters_bp.patch("/<int:character_id>")
def update_character(character_id: int) -> Response:
    changes = update_body(CHARACTER_FIELDS)
    return jsonify(serialize_character(found(_service().update_character(character_id, **changes))))


@characters_bp.delete("/<int:character_id>")
def delete_character(character_id: int) -> tuple[str, int]:
    found(_service().delete_character(character_id))
    return "", 204
