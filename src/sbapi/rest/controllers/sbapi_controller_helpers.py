"""
Request parsing and error responses shared by every controller.
"""

from flask import Flask, Response, abort, json, jsonify, request
from sqlalchemy.exc import DataError, IntegrityError
from werkzeug.exceptions import HTTPException
from werkzeug.wrappers import Response as WerkzeugResponse

MAX_PAGE_SIZE = 100


def page_args() -> dict:
    """Read limit and offset from the query string, or abort with a 400."""
    try:
        limit = int(request.args.get("limit", 10))
        offset = int(request.args.get("offset", 0))
    except ValueError:
        abort(400, "limit and offset must be whole numbers")
    if not 1 <= limit <= MAX_PAGE_SIZE:
        abort(400, f"limit must be between 1 and {MAX_PAGE_SIZE}")
    if offset < 0:
        abort(400, "offset can't be negative")
    return {"limit": limit, "offset": offset}


def _json_object(fields: dict[str, type]) -> dict:
    body = request.get_json()
    if not isinstance(body, dict):
        abort(400, "body must be a JSON object")
    unknown = sorted(body.keys() - fields.keys())
    if unknown:
        abort(400, f"unknown fields: {', '.join(unknown)}")
    for name, value in body.items():
        # type() rather than isinstance(), because True is an instance of int.
        if value is not None and type(value) is not fields[name]:
            kind = "a string" if fields[name] is str else "a whole number"
            abort(400, f"{name} must be {kind}")
    return body


def _is_blank(value) -> bool:
    return value is None or (isinstance(value, str) and not value.strip())


def create_body(fields: dict[str, type], required: tuple[str, ...]) -> dict:
    """Read a POST body, or abort with a 400.

    Args:
        fields (dict[str, type]): Every field allowed in the body, with its type.
        required (tuple[str, ...]): Fields that must be present and not blank.

    Returns:
        dict: The body's fields.
    """
    body = _json_object(fields)
    missing = [name for name in required if _is_blank(body.get(name))]
    if missing:
        abort(400, f"missing required fields: {', '.join(missing)}")
    return body


def update_body(fields: dict[str, type]) -> dict:
    """Read a PATCH body, or abort with a 400.

    Blank and null values are refused because the repositories treat None as
    "leave unchanged", so a field can't be cleared.

    Args:
        fields (dict[str, type]): Every field allowed in the body, with its type.

    Returns:
        dict: The fields to change.
    """
    body = _json_object(fields)
    if not body:
        abort(400, "body must have at least one field to change")
    blank = [name for name, value in body.items() if _is_blank(value)]
    if blank:
        abort(400, f"fields can't be blank or null: {', '.join(blank)}")
    return body


def found[T](row: T | None) -> T:
    """Return the row, or abort with a 404 if there isn't one."""
    if row is None:
        abort(404, "not found")
    return row


def register_error_handlers(app: Flask) -> None:
    """Make every error a JSON body of the form {"error": "..."}."""

    @app.errorhandler(HTTPException)
    def http_error(error: HTTPException) -> WerkzeugResponse:
        # Keep the original response so headers such as Allow survive.
        response = error.get_response()
        response.data = json.dumps({"error": error.description})
        response.content_type = "application/json"
        return response

    @app.errorhandler(IntegrityError)
    def integrity_error(_error: IntegrityError) -> tuple[Response, int]:
        message = "conflicts with existing data or breaks a database rule"
        return jsonify({"error": message}), 409

    @app.errorhandler(DataError)
    def data_error(_error: DataError) -> tuple[Response, int]:
        return jsonify({"error": "a value is too long or out of range"}), 400
