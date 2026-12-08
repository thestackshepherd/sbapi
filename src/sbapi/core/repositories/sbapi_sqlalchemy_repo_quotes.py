"""
SQLAlchemy repository for the quotes table (lines of dialogue).

Wraps a Session handed in by the caller and never opens or commits one itself.
Write methods flush so generated ids are available; the caller commits. See
sbapi_sqlalchemy_repo_actors.py for the pattern.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from sbapi.core.models import Quote


class QuoteRepository:
    """database queries for the quotes table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # READ
    def get_quote_by_id(self, quote_id: int) -> Quote | None:
        """Get a single quote by primary key.

        Args:
            quote_id: the quote's id.

        Returns:
            Quote | None: the matching quote, or None if no row has this id.
        """
        return self.session.get(Quote, quote_id)

    # READ
    def list_quote_by_id(self, limit: int = 10, offset: int = 0) -> list[Quote]:
        """List a page of quotes ordered by id.

        Args:
            limit: maximum number of quotes to return.
            offset: number of quotes to skip before the page starts.

        Returns:
            list[Quote]: the page of quotes; empty if the offset is past the end.
        """
        statement = select(Quote).order_by(Quote.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
