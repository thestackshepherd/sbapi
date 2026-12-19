"""
Service layer for quotes, shared by the REST and MCP front ends.

Services open the session the repositories work in, and commit it when they
write.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Quote
from sbapi.core.repositories import QuoteRepository


class QuoteService:
    """quote use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db

    # --- Read Method ---------
    def get_quote(self, quote_id: int) -> Quote | None:
        """Get a quote by id.

        Args:
            quote_id (int): Id of the quote.

        Returns:
            Quote | None: The matching quote, or None if there is no such quote.
        """
        with self.db.get_session() as session:
            return QuoteRepository(session).get_quote_by_id(quote_id)

    # --- Read Method ---------
    def list_quotes(self, limit: int = 10, offset: int = 0) -> list[Quote]:
        """List quotes sorted by id, one page at a time.

        Args:
            limit (int, optional): Number of quotes to return. Defaults to 10.
            offset (int, optional): Number of quotes to skip from the beginning. Defaults to 0.

        Returns:
            list[Quote]: List of quotes.
        """
        with self.db.get_session() as session:
            return QuoteRepository(session).list_quote_by_id(limit, offset)

    # --- Create Method ---------
    def create_quote(self, **fields) -> Quote:
        """Create a quote and commit it.

        Args:
            **fields: Fields accepted by QuoteRepository.create_quote.

        Returns:
            Quote: The new quote.
        """
        with self.db.get_session() as session:
            quote = QuoteRepository(session).create_quote(**fields)
            session.commit()
            return quote

    # --- Update Method ---------
    def update_quote(self, quote_id: int, **changes) -> Quote | None:
        """Update a quote by id and commit the change.

        Args:
            quote_id (int): Id of the quote.
            **changes: Fields accepted by QuoteRepository.update_quote_by_id.

        Returns:
            Quote | None: The updated quote, or None if there is no such quote.
        """
        with self.db.get_session() as session:
            quote = QuoteRepository(session).update_quote_by_id(quote_id, **changes)
            session.commit()
            return quote

    # --- Delete Method ---------
    def delete_quote(self, quote_id: int) -> Quote | None:
        """Delete a quote by id and commit the deletion.

        Args:
            quote_id (int): Id of the quote.

        Returns:
            Quote | None: The deleted quote, or None if there is no such quote.
        """
        with self.db.get_session() as session:
            quote = QuoteRepository(session).delete_quote_by_id(quote_id)
            session.commit()
            return quote
