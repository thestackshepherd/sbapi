"""
SQLAlchemy repository for the characters table.
This repository contains the ORM queries for the characters table.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from sbapi.core.models import Character


class CharacterRepository:
    """database queries for the characters table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create_character(self, character: Character) -> None:
        """Add a new character.

        Adds the character to the session. The service layer
        decides when to commit.

        Args:
            character (Character): Character to add.
        """
        self.session.add(character)

    def get_character_by_id(self, character_id: int) -> Character | None:
        """Get a character by id.

        Queries the database for a single character by its primary key.

        Args:
            character_id (int): Id of the character to retrieve.

        Returns:
            Character | None: The matching character, or None if no character has that id.
        """
        return self.session.get(Character, character_id)

    def get_character_by_name(self, character_name: str) -> Character | None:
        """Get a character by name, ignoring case and extra surrounding spaces.

        Queries the database for a character whose name matches the given
        name after trimming surrounding spaces and ignoring case.

        Args:
            character_name (str): Name of the character to retrieve.

        Returns:
            Character | None: The matching character, or None if no character has that name.
        """
        return self.session.scalar(
            select(Character).where(
                func.lower(Character.character_name) == character_name.strip().lower()
            )
        )

    def list_all(self) -> list[Character]:
        """List all characters sorted by id.

        Queries the database for every character ordered by id,
        with no paging.

        Returns:
            list[Character]: List of all characters.
        """
        return list(self.session.scalars(select(Character).order_by(Character.id)))

    # READ
    def list_character_by_name(
        self, limit: int = 10, offset: int = 0
    ) -> list[Character]:
        """List characters sorted by name, one page at a time.

        Queries the database for characters ordered by name returning
        a list of retrieved characters.

        Args:
            limit (int, optional): Number of characters to return. Defaults to 10.
            offset (int, optional): Number of characters to skip from the beginning. Defaults to 0.

        Returns:
            list[Character]: List of characters.
        """
        statement = (
            select(Character)
            .order_by(Character.character_name, Character.id)
            .limit(limit)
            .offset(offset)
        )
        return list(self.session.scalars(statement))

    # READ
    def list_character_by_id(
        self, limit: int = 10, offset: int = 0
    ) -> list[Character]:
        """List characters sorted by id, one page at a time.

        Queries the database for characters ordered by id returning
        a list of retrieved characters.

        Args:
            limit (int, optional): Number of characters to return. Defaults to 10.
            offset (int, optional): Number of characters to skip from the beginning. Defaults to 0.

        Returns:
            list[Character]: List of characters.
        """
        statement = select(Character).order_by(Character.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
