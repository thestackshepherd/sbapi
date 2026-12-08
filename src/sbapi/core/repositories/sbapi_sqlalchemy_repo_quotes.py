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
        """Get a quote by id."""
        return self.session.get(Quote, quote_id)

    # READ
    def list_quote_by_id(self, limit: int = 10, offset: int = 0) -> list[Quote]:
        """List quotes sorted by id, one page at a time."""
        statement = select(Quote).order_by(Quote.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
