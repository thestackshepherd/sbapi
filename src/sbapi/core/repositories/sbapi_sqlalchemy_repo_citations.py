"""
SQLAlchemy repository for the citations table.
This repository contains the ORM queries for the citations table.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from sbapi.core.models import Citation


class CitationRepository:
    """Database queries for the citations table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # --- Read Method ---------
    def get_citation_by_id(self, citation_id: int) -> Citation | None:
        """Get a citation by id.

        Queries the database for a single citation by its primary key.

        Args:
            citation_id (int): Id of the citation to retrieve.

        Returns:
            Citation | None: The matching citation, or None if no citation has that id.
        """
        return self.session.get(Citation, citation_id)

    # --- Read Method ---------
    def list_citation_by_id(self, limit: int = 10, offset: int = 0) -> list[Citation]:
        """List citations sorted by id, one page at a time.

        Queries the database for citations ordered by id returning
        a list of retrieved citations.

        Args:
            limit (int, optional): Number of citations to return. Defaults to 10.
            offset (int, optional): Number of citations to skip from the beginning. Defaults to 0.

        Returns:
            list[Citation]: List of citations.
        """
        statement = select(Citation).order_by(Citation.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))

    # --- Create Method ---------
    def create_citation(
        self,
        citation_number: int,
        source_text: str,
        *,
        source_url: str | None = None,
        character_id: int | None = None,
        planet_id: int | None = None,
        vehicle_id: int | None = None,
        item_id: int | None = None,
        actor_id: int | None = None,
        quote_id: int | None = None,
    ) -> Citation:
        """Create a citation.

        Adds a new citation with the given fields to the session. A
        citation must point at exactly one subject, so pass exactly one of
        character_id, planet_id, vehicle_id, item_id, actor_id or quote_id;
        the database rejects anything else when the service layer commits.
        The id is set once it does.

        Args:
            citation_number (int): Number of the citation on its subject.
            source_text (str): Text describing the source.
            source_url (str, optional): URL of the source. Defaults to None.
            character_id (int, optional): Id of the character the citation backs. Defaults to None.
            planet_id (int, optional): Id of the planet the citation backs. Defaults to None.
            vehicle_id (int, optional): Id of the vehicle the citation backs. Defaults to None.
            item_id (int, optional): Id of the item the citation backs. Defaults to None.
            actor_id (int, optional): Id of the actor the citation backs. Defaults to None.
            quote_id (int, optional): Id of the quote the citation backs. Defaults to None.

        Returns:
            Citation: The new citation.
        """
        new_citation = Citation(
            citation_number=citation_number,
            source_text=source_text,
            source_url=source_url,
            character_id=character_id,
            planet_id=planet_id,
            vehicle_id=vehicle_id,
            item_id=item_id,
            actor_id=actor_id,
            quote_id=quote_id,
        )
        self.session.add(new_citation)
        return new_citation

    # --- Update Method ---------
    def update_citation_by_id(
        self,
        citation_id: int,
        *,
        citation_number: int | None = None,
        source_text: str | None = None,
        source_url: str | None = None,
    ) -> Citation | None:
        """Update a citation by id.

        Finds the citation with the given id and changes only the fields
        that are passed, in place. Fields left as None are not changed, so
        a field can't be cleared here. The subject the citation points at
        can't be changed here either; delete it and create a new one. The
        service layer decides when to commit.

        Args:
            citation_id (int): Id of the citation to update.
            citation_number (int, optional): New number of the citation. Defaults to None.
            source_text (str, optional): New text describing the source. Defaults to None.
            source_url (str, optional): New URL of the source. Defaults to None.

        Returns:
            Citation | None: The updated citation, or None if no citation has that id.
        """
        citation = self.session.get(Citation, citation_id)
        if citation is None:
            return None
        changes = {
            "citation_number": citation_number,
            "source_text": source_text,
            "source_url": source_url,
        }
        for field, value in changes.items():
            if value is not None:
                setattr(citation, field, value)
        return citation

    # --- Delete Method ---------
    def delete_citation_by_id(self, citation_id: int) -> Citation | None:
        """Delete a citation by id.

        Finds the citation with the given id and marks it for deletion.
        The service layer decides when to commit.

        Args:
            citation_id (int): Id of the citation to delete.

        Returns:
            Citation | None: The deleted citation, or None if no citation has that id.
        """
        citation = self.session.get(Citation, citation_id)
        if citation is None:
            return None
        self.session.delete(citation)
        return citation
