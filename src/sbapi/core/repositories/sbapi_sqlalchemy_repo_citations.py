"""
SQLAlchemy repository for the citations table.
This repository contains the ORM queries for the citations table.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from sbapi.core.models import Citation


class CitationRepository:
    """database queries for the citations table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # READ
    def get_citation_by_id(self, citation_id: int) -> Citation | None:
        """Get a citation by id.

        Queries the database for a single citation by its primary key.

        Args:
            citation_id (int): Id of the citation to retrieve.

        Returns:
            Citation | None: The matching citation, or None if no citation has that id.
        """
        return self.session.get(Citation, citation_id)

    # READ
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
