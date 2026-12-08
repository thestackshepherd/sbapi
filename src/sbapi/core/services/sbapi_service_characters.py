"""
Service layer for characters, shared by the REST and MCP front ends.

Services open the session the repositories work in, and commit it when they
write.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Character
from sbapi.core.repositories import CharacterRepository


class CharacterService:
    """character use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db

    def list_characters(self) -> list[Character]:
        """list every character ordered by id"""
        with self.db.get_session() as session:
            return CharacterRepository(session).list_all()
