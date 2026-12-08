"""
SQLAlchemy repository for the trivia table (trivia and behind-the-scenes notes).

Wraps a Session handed in by the caller and never opens or commits one itself.
Write methods flush so generated ids are available; the caller commits. See
sbapi_sqlalchemy_repo_actors.py for the pattern.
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
        """Get a single trivia by primary key.

        Args:
            trivia_id: the trivia's id.

        Returns:
            Trivia | None: the matching trivia, or None if no row has this id.
        """
        return self.session.get(Trivia, trivia_id)

    # READ
    def list_trivia_by_id(self, limit: int = 10, offset: int = 0) -> list[Trivia]:
        """List a page of trivia ordered by id.

        Args:
            limit: maximum number of trivia to return.
            offset: number of trivia to skip before the page starts.

        Returns:
            list[Trivia]: the page of trivia; empty if the offset is past the end.
        """
        statement = select(Trivia).order_by(Trivia.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
