"""_summary_
Entry point for SBAPI.
"""

from flask import Flask, Response, jsonify
from sqlalchemy import text

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.rest.controllers.sbapi_controller_actors import (
    actors_bp,
    character_actors_bp,
)
from sbapi.rest.controllers.sbapi_controller_characters import characters_bp
from sbapi.rest.controllers.sbapi_controller_citations import citations_bp
from sbapi.rest.controllers.sbapi_controller_helpers import register_error_handlers
from sbapi.rest.controllers.sbapi_controller_items import items_bp
from sbapi.rest.controllers.sbapi_controller_planets import planets_bp
from sbapi.rest.controllers.sbapi_controller_quotes import quotes_bp
from sbapi.rest.controllers.sbapi_controller_trivia import trivia_bp
from sbapi.rest.controllers.sbapi_controller_vehicles import (
    vehicle_crew_bp,
    vehicles_bp,
)

BLUEPRINTS = (
    actors_bp,
    character_actors_bp,
    characters_bp,
    citations_bp,
    items_bp,
    planets_bp,
    quotes_bp,
    trivia_bp,
    vehicle_crew_bp,
    vehicles_bp,
)


def create_app(db: SbapiDbConnection | None = None) -> Flask:
    """__summary__
    creates the application entry point
    """
    app = Flask(__name__)
    app.extensions["sbapidb_connection"] = db or SbapiDbConnection()
    for blueprint in BLUEPRINTS:
        app.register_blueprint(blueprint)
    register_error_handlers(app)

    @app.get("/api/health")
    def health() -> Response:
        with app.extensions["sbapidb_connection"].get_session() as session:
            session.execute(text("SELECT 1"))
        return jsonify({"status": "ok"})

    return app
