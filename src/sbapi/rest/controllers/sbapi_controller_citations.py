from flask import Blueprint, Response, current_app, jsonify

from sbapi.core.models import Citation
from sbapi.core.services import CitationService
from sbapi.rest.controllers.sbapi_controller_helpers import (
    create_body,
    found,
    page_args,
    update_body,
)


def _service() -> CitationService:
    return CitationService(current_app.extensions["sbapidb_connection"])


citations_bp = Blueprint("citations", __name__, url_prefix="/api/citations")

CITATION_FIELDS = {
    "citation_number": int,
    "source_text": str,
    "source_url": str,
    "character_id": int,
    "planet_id": int,
    "vehicle_id": int,
    "item_id": int,
    "actor_id": int,
    "quote_id": int,
}
CITATION_UPDATE_FIELDS = {
    "citation_number": int,
    "source_text": str,
    "source_url": str,
}


def serialize_citation(citation: Citation) -> dict:
    return {
        "id": citation.id,
        "citation_number": citation.citation_number,
        "source_text": citation.source_text,
        "source_url": citation.source_url,
        "character_id": citation.character_id,
        "planet_id": citation.planet_id,
        "vehicle_id": citation.vehicle_id,
        "item_id": citation.item_id,
        "actor_id": citation.actor_id,
        "quote_id": citation.quote_id,
    }


@citations_bp.get("")
def list_citations() -> Response:
    rows = _service().list_citations(**page_args())
    return jsonify([serialize_citation(row) for row in rows])


@citations_bp.get("/<int:citation_id>")
def get_citation(citation_id: int) -> Response:
    return jsonify(serialize_citation(found(_service().get_citation(citation_id))))


@citations_bp.post("")
def create_citation() -> tuple[Response, int]:
    body = create_body(CITATION_FIELDS, required=("citation_number", "source_text"))
    return jsonify(serialize_citation(_service().create_citation(**body))), 201


@citations_bp.patch("/<int:citation_id>")
def update_citation(citation_id: int) -> Response:
    changes = update_body(CITATION_UPDATE_FIELDS)
    return jsonify(serialize_citation(found(_service().update_citation(citation_id, **changes))))


@citations_bp.delete("/<int:citation_id>")
def delete_citation(citation_id: int) -> tuple[str, int]:
    found(_service().delete_citation(citation_id))
    return "", 204
