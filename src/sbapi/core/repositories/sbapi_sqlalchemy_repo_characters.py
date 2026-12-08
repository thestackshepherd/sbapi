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
        """Add a new character."""
        self.session.add(character)

    def get_character_by_id(self, character_id: int) -> Character | None:
        """Get a character by id."""
        return self.session.get(Character, character_id)

    def get_character_by_name(self, character_name: str) -> Character | None:
        """Get a character by name, ignoring case and extra surrounding spaces."""
        return self.session.scalar(
            select(Character).where(
                func.lower(Character.character_name) == character_name.strip().lower()
            )
        )

    def list_all(self) -> list[Character]:
        """List all characters sorted by id."""
        return list(self.session.scalars(select(Character).order_by(Character.id)))

    # READ
    def list_character_by_name(
        self, limit: int = 10, offset: int = 0
    ) -> list[Character]:
        """List characters sorted by name, one page at a time."""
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
        """List characters sorted by id, one page at a time."""
        statement = select(Character).order_by(Character.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
