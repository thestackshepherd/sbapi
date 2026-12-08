"""
Service layer for planets, shared by the REST and MCP front ends.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Planet  # noqa: F401
from sbapi.core.repositories import PlanetRepository  # noqa: F401


class PlanetService:
    """planet use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db
