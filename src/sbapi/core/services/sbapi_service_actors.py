"""
Service layer for actors, shared by the REST and MCP front ends.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Actor, CharacterActor  # noqa: F401
from sbapi.core.repositories import ActorRepository  # noqa: F401


class ActorService:
    """actor use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db
