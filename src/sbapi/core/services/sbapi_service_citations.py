"""
Service layer for citations, shared by the REST and MCP front ends.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Citation  # noqa: F401
from sbapi.core.repositories import CitationRepository  # noqa: F401


class CitationService:
    """citation use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db
