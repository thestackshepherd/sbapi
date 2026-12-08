"""
Service layer for quotes, shared by the REST and MCP front ends.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Quote  # noqa: F401
from sbapi.core.repositories import QuoteRepository  # noqa: F401


class QuoteService:
    """quote use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db
