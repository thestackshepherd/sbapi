"""
SQLAlchemy repository for the quotes table.
This repository contains the ORM queries for the quotes table.
Service layer commits and owns data manipulation & decides when to commit.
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
        """Get a quote by id.

        Queries the database for a single quote by its primary key.

        Args:
            quote_id (int): Id of the quote to retrieve.

        Returns:
            Quote | None: The matching quote, or None if no quote has that id.
        """
        return self.session.get(Quote, quote_id)

    # READ
    def list_quote_by_id(self, limit: int = 10, offset: int = 0) -> list[Quote]:
        """List quotes sorted by id, one page at a time.

        Queries the database for quotes ordered by id returning
        a list of retrieved quotes.

        Args:
            limit (int, optional): Number of quotes to return. Defaults to 10.
            offset (int, optional): Number of quotes to skip from the beginning. Defaults to 0.

        Returns:
            list[Quote]: List of quotes.
        """
        statement = select(Quote).order_by(Quote.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
