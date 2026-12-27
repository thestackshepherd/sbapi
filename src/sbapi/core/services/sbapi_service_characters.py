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

    # --- Read Method ---------
    def get_character(self, character_id: int) -> Character | None:
        """Get a character by id.

        Args:
            character_id (int): Id of the character.

        Returns:
            Character | None: The matching character, or None if there is no such character.
        """
        with self.db.get_session() as session:
            return CharacterRepository(session).get_character_by_id(character_id)

    # --- Read Method ---------
    def list_characters(self, limit: int = 10, offset: int = 0) -> list[Character]:
        """List characters sorted by id, one page at a time.

        Args:
            limit (int, optional): Number of characters to return. Defaults to 10.
            offset (int, optional): Number of characters to skip from the beginning. Defaults to 0.

        Returns:
            list[Character]: List of characters.
        """
        with self.db.get_session() as session:
            return CharacterRepository(session).list_character_by_id(limit, offset)

    # --- Create Method ---------
    def create_character(self, **fields) -> Character:
        """Create a character and commit it.

        Args:
            **fields: Fields accepted by CharacterRepository.create_character.

        Returns:
            Character: The new character.
        """
        with self.db.get_session() as session:
            character = CharacterRepository(session).create_character(**fields)
            session.commit()
            return character

    # --- Update Method ---------
    def update_character(self, character_id: int, **changes) -> Character | None:
        """Update a character by id and commit the change.

        Args:
            character_id (int): Id of the character.
            **changes: Fields accepted by CharacterRepository.update_character_by_id.

        Returns:
            Character | None: The updated character, or None if there is no such character.
        """
        with self.db.get_session() as session:
            character = CharacterRepository(session).update_character_by_id(character_id, **changes)
            session.commit()
            return character

    # --- Delete Method ---------
    def delete_character(self, character_id: int) -> Character | None:
        """Delete a character by id and commit the deletion.

        Args:
            character_id (int): Id of the character.

        Returns:
            Character | None: The deleted character, or None if there is no such character.
        """
        with self.db.get_session() as session:
            character = CharacterRepository(session).delete_character_by_id(character_id)
            session.commit()
            return character
