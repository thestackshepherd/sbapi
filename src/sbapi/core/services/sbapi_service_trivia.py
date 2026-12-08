"""
Service layer for trivia, shared by the REST and MCP front ends.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Trivia  # noqa: F401
from sbapi.core.repositories import TriviaRepository  # noqa: F401


class TriviaService:
    """trivia use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db
