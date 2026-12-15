"""
SQLAlchemy repository for the characters table.
This repository contains the ORM queries for the characters table.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from sbapi.core.models import Character


class CharacterRepository:
    """Database queries for the characters table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # --- Read Method ---------
    def get_character_by_id(self, character_id: int) -> Character | None:
        """Get a character by id.

        Queries the database for a single character by its primary key.

        Args:
            character_id (int): Id of the character to retrieve.

        Returns:
            Character | None: The matching character, or None if no character has that id.
        """
        return self.session.get(Character, character_id)

    # --- Read Method ---------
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

    # --- Read Method ---------
    def list_all(self) -> list[Character]:
        """List all characters sorted by id.

        Queries the database for every character ordered by id,
        with no paging.

        Returns:
            list[Character]: List of all characters.
        """
        return list(self.session.scalars(select(Character).order_by(Character.id)))

    # --- Read Method ---------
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

    # --- Read Method ---------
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

    # --- Create Method ---------
    def create_character(
        self,
        character_name: str,
        *,
        full_name: str | None = None,
        species: str | None = None,
        gender: str | None = None,
        character_role: str | None = None,
        parody_of: str | None = None,
        homeworld_id: int | None = None,
        image_url: str | None = None,
        source_url: str | None = None,
    ) -> Character:
        """Create a character.

        Adds a new character with the given fields to the session. Extra
        surrounding spaces are trimmed from the name. The service layer
        decides when to commit, and the id is set once it does.

        Args:
            character_name (str): Name of the character to create.
            full_name (str, optional): Full name of the character. Defaults to None.
            species (str, optional): Species of the character. Defaults to None.
            gender (str, optional): Gender of the character. Defaults to None.
            character_role (str, optional): Role of the character in the film. Defaults to None.
            parody_of (str, optional): What the character parodies. Defaults to None.
            homeworld_id (int, optional): Id of the character's home planet. Defaults to None.
            image_url (str, optional): URL of an image of the character. Defaults to None.
            source_url (str, optional): URL of the source for the character's data. Defaults to None.

        Returns:
            Character: The new character.
        """
        new_character = Character(
            character_name=character_name.strip(),
            full_name=full_name,
            species=species,
            gender=gender,
            character_role=character_role,
            parody_of=parody_of,
            homeworld_id=homeworld_id,
            image_url=image_url,
            source_url=source_url,
        )
        self.session.add(new_character)
        return new_character

    # --- Update Method ---------
    def update_character_by_id(
        self,
        character_id: int,
        *,
        character_name: str | None = None,
        full_name: str | None = None,
        species: str | None = None,
        gender: str | None = None,
        character_role: str | None = None,
        parody_of: str | None = None,
        homeworld_id: int | None = None,
        image_url: str | None = None,
        source_url: str | None = None,
    ) -> Character | None:
        """Update a character by id.

        Finds the character with the given id and changes only the fields
        that are passed, in place, so its id and links are kept. Fields
        left as None are not changed, so a field can't be cleared here.
        Extra surrounding spaces are trimmed from the name. The service
        layer decides when to commit.

        Args:
            character_id (int): Id of the character to update.
            character_name (str, optional): New name for the character. Defaults to None.
            full_name (str, optional): New full name of the character. Defaults to None.
            species (str, optional): New species of the character. Defaults to None.
            gender (str, optional): New gender of the character. Defaults to None.
            character_role (str, optional): New role of the character in the film. Defaults to None.
            parody_of (str, optional): New parody target of the character. Defaults to None.
            homeworld_id (int, optional): Id of the character's new home planet. Defaults to None.
            image_url (str, optional): New image URL for the character. Defaults to None.
            source_url (str, optional): New source URL for the character's data. Defaults to None.

        Returns:
            Character | None: The updated character, or None if no character has that id.
        """
        character = self.session.get(Character, character_id)
        if character is None:
            return None
        if character_name is not None:
            character.character_name = character_name.strip()
        changes = {
            "full_name": full_name,
            "species": species,
            "gender": gender,
            "character_role": character_role,
            "parody_of": parody_of,
            "homeworld_id": homeworld_id,
            "image_url": image_url,
            "source_url": source_url,
        }
        for field, value in changes.items():
            if value is not None:
                setattr(character, field, value)
        return character

    # --- Delete Method ---------
    def delete_character_by_id(self, character_id: int) -> Character | None:
        """Delete a character by id.

        Finds the character with the given id and marks it for deletion.
        When the service layer commits, the database also deletes the
        character's actor links, vehicle crew roles, citations and trivia
        through ON DELETE CASCADE, and clears the character from their
        quotes and owned items through ON DELETE SET NULL.

        Args:
            character_id (int): Id of the character to delete.

        Returns:
            Character | None: The deleted character, or None if no character has that id.
        """
        character = self.session.get(Character, character_id)
        if character is None:
            return None
        self.session.delete(character)
        return character
