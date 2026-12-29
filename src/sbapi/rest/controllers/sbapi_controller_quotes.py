from flask import Blueprint, Response, current_app, jsonify

from sbapi.core.models import Quote
from sbapi.core.services import QuoteService
from sbapi.rest.controllers.sbapi_controller_helpers import (
    create_body,
    found,
    page_args,
    update_body,
)


def _service() -> QuoteService:
    return QuoteService(current_app.extensions["sbapidb_connection"])


quotes_bp = Blueprint("quotes", __name__, url_prefix="/api/quotes")

QUOTE_FIELDS = {
    "quote_text": str,
    "character_id": int,
    "source_url": str,
}


def serialize_quote(quote: Quote) -> dict:
    return {
        "id": quote.id,
        "quote_text": quote.quote_text,
        "character_id": quote.character_id,
        "source_url": quote.source_url,
        "last_updated": quote.last_updated.isoformat()
        if quote.last_updated
        else None,
    }


@quotes_bp.get("")
def list_quotes() -> Response:
    rows = _service().list_quotes(**page_args())
    return jsonify([serialize_quote(row) for row in rows])


@quotes_bp.get("/<int:quote_id>")
def get_quote(quote_id: int) -> Response:
    return jsonify(serialize_quote(found(_service().get_quote(quote_id))))


@quotes_bp.post("")
def create_quote() -> tuple[Response, int]:
    body = create_body(QUOTE_FIELDS, required=("quote_text",))
    return jsonify(serialize_quote(_service().create_quote(**body))), 201


@quotes_bp.patch("/<int:quote_id>")
def update_quote(quote_id: int) -> Response:
    changes = update_body(QUOTE_FIELDS)
    return jsonify(serialize_quote(found(_service().update_quote(quote_id, **changes))))


@quotes_bp.delete("/<int:quote_id>")
def delete_quote(quote_id: int) -> tuple[str, int]:
    found(_service().delete_quote(quote_id))
    return "", 204
