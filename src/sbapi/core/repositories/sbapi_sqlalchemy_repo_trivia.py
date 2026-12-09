"""
SQLAlchemy repository for the trivia table.
This repository contains the ORM queries for the trivia table.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from sbapi.core.models import Trivia


class TriviaRepository:
    """database queries for the trivia table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # READ
    def get_trivia_by_id(self, trivia_id: int) -> Trivia | None:
        """Get a trivia entry by id.

        Queries the database for a single trivia entry by its primary key.

        Args:
            trivia_id (int): Id of the trivia entry to retrieve.

        Returns:
            Trivia | None: The matching trivia entry, or None if no trivia entry has that id.
        """
        return self.session.get(Trivia, trivia_id)

    # READ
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
