from flask import Blueprint, Response, current_app, jsonify

from sbapi.core.models import Item
from sbapi.core.services import ItemService
from sbapi.rest.controllers.sbapi_controller_helpers import (
    create_body,
    found,
    page_args,
    update_body,
)


def _service() -> ItemService:
    return ItemService(current_app.extensions["sbapidb_connection"])


items_bp = Blueprint("items", __name__, url_prefix="/api/items")

ITEM_FIELDS = {
    "item_name": str,
    "item_type": str,
    "description": str,
    "parody_of": str,
    "owner_character_id": int,
    "image_url": str,
    "source_url": str,
}


def serialize_item(item: Item) -> dict:
    return {
        "id": item.id,
        "item_name": item.item_name,
        "item_type": item.item_type,
        "description": item.description,
        "parody_of": item.parody_of,
        "owner_character_id": item.owner_character_id,
        "image_url": item.image_url,
        "source_url": item.source_url,
        "last_updated": item.last_updated.isoformat()
        if item.last_updated
        else None,
    }


@items_bp.get("")
def list_items() -> Response:
    rows = _service().list_items(**page_args())
    return jsonify([serialize_item(row) for row in rows])


@items_bp.get("/<int:item_id>")
def get_item(item_id: int) -> Response:
    return jsonify(serialize_item(found(_service().get_item(item_id))))


@items_bp.post("")
def create_item() -> tuple[Response, int]:
    body = create_body(ITEM_FIELDS, required=("item_name", "item_type"))
    return jsonify(serialize_item(_service().create_item(**body))), 201


@items_bp.patch("/<int:item_id>")
def update_item(item_id: int) -> Response:
    changes = update_body(ITEM_FIELDS)
    return jsonify(serialize_item(found(_service().update_item(item_id, **changes))))


@items_bp.delete("/<int:item_id>")
def delete_item(item_id: int) -> tuple[str, int]:
    found(_service().delete_item(item_id))
    return "", 204
