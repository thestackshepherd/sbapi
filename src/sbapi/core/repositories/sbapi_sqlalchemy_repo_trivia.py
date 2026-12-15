"""
SQLAlchemy repository for the trivia table.
This repository contains the ORM queries for the trivia table.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from sbapi.core.models import Trivia


class TriviaRepository:
    """Database queries for the trivia table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # --- Read Method ---------
    def get_trivia_by_id(self, trivia_id: int) -> Trivia | None:
        """Get a trivia entry by id.

        Queries the database for a single trivia entry by its primary key.

        Args:
            trivia_id (int): Id of the trivia entry to retrieve.

        Returns:
            Trivia | None: The matching trivia entry, or None if no trivia entry has that id.
        """
        return self.session.get(Trivia, trivia_id)

    # --- Read Method ---------
    def list_trivia_by_id(self, limit: int = 10, offset: int = 0) -> list[Trivia]:
        """List trivia sorted by id, one page at a time.

        Queries the database for trivia entries ordered by id returning
        a list of retrieved trivia entries.

        Args:
            limit (int, optional): Number of trivia entries to return. Defaults to 10.
            offset (int, optional): Number of trivia entries to skip from the beginning. Defaults to 0.

        Returns:
            list[Trivia]: List of trivia entries.
        """
        statement = select(Trivia).order_by(Trivia.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))

    # --- Create Method ---------
    def create_trivia(
        self,
        trivia_text: str | None = None,
        *,
        trivia_kind: str | None = None,
        character_id: int | None = None,
        planet_id: int | None = None,
        vehicle_id: int | None = None,
        item_id: int | None = None,
        actor_id: int | None = None,
    ) -> Trivia:
        """Create a trivia entry.

        Adds a new trivia entry with the given fields to the session. A
        trivia entry must point at exactly one subject, so pass exactly one
        of character_id, planet_id, vehicle_id, item_id or actor_id; the
        database rejects anything else when the service layer commits.
        The id is set once it does.

        Args:
            trivia_text (str, optional): Text of the trivia entry. Defaults to None.
            trivia_kind (str, optional): Kind of entry: trivia or behind_the_scenes.
                Defaults to None, which lets the database use trivia.
            character_id (int, optional): Id of the character the entry is about. Defaults to None.
            planet_id (int, optional): Id of the planet the entry is about. Defaults to None.
            vehicle_id (int, optional): Id of the vehicle the entry is about. Defaults to None.
            item_id (int, optional): Id of the item the entry is about. Defaults to None.
            actor_id (int, optional): Id of the actor the entry is about. Defaults to None.

        Returns:
            Trivia: The new trivia entry.
        """
        new_trivia = Trivia(
            trivia_text=trivia_text,
            character_id=character_id,
            planet_id=planet_id,
            vehicle_id=vehicle_id,
            item_id=item_id,
            actor_id=actor_id,
        )
        if trivia_kind is not None:
            new_trivia.trivia_kind = trivia_kind
        self.session.add(new_trivia)
        return new_trivia

    # --- Update Method ---------
    def update_trivia_by_id(
        self,
        trivia_id: int,
        *,
        trivia_text: str | None = None,
        trivia_kind: str | None = None,
    ) -> Trivia | None:
        """Update a trivia entry by id.

        Finds the trivia entry with the given id and changes only the
        fields that are passed, in place. Fields left as None are not
        changed, so a field can't be cleared here. The subject the entry
        is about can't be changed here either; delete it and create a new
        one. The service layer decides when to commit.

        Args:
            trivia_id (int): Id of the trivia entry to update.
            trivia_text (str, optional): New text of the trivia entry. Defaults to None.
            trivia_kind (str, optional): New kind of entry: trivia or behind_the_scenes. Defaults to None.

        Returns:
            Trivia | None: The updated trivia entry, or None if no trivia entry has that id.
        """
        trivia = self.session.get(Trivia, trivia_id)
        if trivia is None:
            return None
        changes = {
            "trivia_text": trivia_text,
            "trivia_kind": trivia_kind,
        }
        for field, value in changes.items():
            if value is not None:
                setattr(trivia, field, value)
        return trivia

    # --- Delete Method ---------
    def delete_trivia_by_id(self, trivia_id: int) -> Trivia | None:
        """Delete a trivia entry by id.

        Finds the trivia entry with the given id and marks it for deletion.
        The service layer decides when to commit.

        Args:
            trivia_id (int): Id of the trivia entry to delete.

        Returns:
            Trivia | None: The deleted trivia entry, or None if no trivia entry has that id.
        """
        trivia = self.session.get(Trivia, trivia_id)
        if trivia is None:
            return None
        self.session.delete(trivia)
        return trivia
