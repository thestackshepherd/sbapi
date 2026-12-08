"""_summary_
Entry point for SBAPI.
"""

from flask import Flask, jsonify
from sqlalchemy import text

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.rest.controllers.sbapi_controller_characters import characters_bp


def create_app() -> Flask:
    """__summary__
    creates the application entry point
    """
    app = Flask(__name__)
    app.extensions["sbapidb_connection"] = SbapiDbConnection()
    app.register_blueprint(characters_bp)

    @app.get("/api/health")
    def health():
        with app.extensions["sbapidb_connection"].get_session() as session:
            session.execute(text("SELECT 1"))
        return jsonify({"status": "ok"})

    return app
