"""
SQLAlchemy repository for the characters table (characters in the film).

Wraps a Session handed in by the caller and never opens or commits one itself.
Write methods flush so generated ids are available; the caller commits. See
sbapi_sqlalchemy_repo_actors.py for the pattern.
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from sbapi.core.models import Character


class CharacterRepository:
    """database queries for the characters table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create_character(self, character: Character) -> None:
        """create a new character"""
        self.session.add(character)

    def get_character_by_id(self, character_id: int) -> Character | None:
        """get a character by id"""
        return self.session.get(Character, character_id)

    def get_character_by_name(self, character_name: str) -> Character | None:
        """get a character by name, ignoring case and surrounding whitespace"""
        return self.session.scalar(
            select(Character).where(
                func.lower(Character.character_name) == character_name.strip().lower()
            )
        )

    def list_all(self) -> list[Character]:
        """list every character ordered by id"""
        return list(self.session.scalars(select(Character).order_by(Character.id)))

    # READ
    def list_character_by_name(
        self, limit: int = 10, offset: int = 0
    ) -> list[Character]:
        """List a page of characters ordered by character_name.

        Args:
            limit: maximum number of characters to return.
            offset: number of characters to skip before the page starts.

        Returns:
            list[Character]: the page of characters; empty if the offset is past the end.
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
        """List a page of characters ordered by id.

        Args:
            limit: maximum number of characters to return.
            offset: number of characters to skip before the page starts.

        Returns:
            list[Character]: the page of characters; empty if the offset is past the end.
        """
        statement = select(Character).order_by(Character.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
