"""
SQLAlchemy repository for the quotes table.
This repository contains the ORM queries for the quotes table.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from sbapi.core.models import Quote


class QuoteRepository:
    """Database queries for the quotes table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # --- Read Method ---------
    def get_quote_by_id(self, quote_id: int) -> Quote | None:
        """Get a quote by id.

        Queries the database for a single quote by its primary key.

        Args:
            quote_id (int): Id of the quote to retrieve.

        Returns:
            Quote | None: The matching quote, or None if no quote has that id.
        """
        return self.session.get(Quote, quote_id)

    # --- Read Method ---------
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

    # --- Create Method ---------
    def create_quote(
        self,
        quote_text: str,
        *,
        character_id: int | None = None,
        source_url: str | None = None,
    ) -> Quote:
        """Create a quote.

        Adds a new quote with the given fields to the session. The
        service layer decides when to commit, and the id is set once it does.

        Args:
            quote_text (str): Text of the quote to create.
            character_id (int, optional): Id of the character who says the quote. Defaults to None.
            source_url (str, optional): URL of the source for the quote. Defaults to None.

        Returns:
            Quote: The new quote.
        """
        new_quote = Quote(
            quote_text=quote_text,
            character_id=character_id,
            source_url=source_url,
        )
        self.session.add(new_quote)
        return new_quote

    # --- Update Method ---------
    def update_quote_by_id(
        self,
        quote_id: int,
        *,
        quote_text: str | None = None,
        character_id: int | None = None,
        source_url: str | None = None,
    ) -> Quote | None:
        """Update a quote by id.

        Finds the quote with the given id and changes only the fields
        that are passed, in place, so its id and citations are kept.
        Fields left as None are not changed, so a field can't be cleared
        here. The service layer decides when to commit.

        Args:
            quote_id (int): Id of the quote to update.
            quote_text (str, optional): New text of the quote. Defaults to None.
            character_id (int, optional): Id of the character who now says the quote. Defaults to None.
            source_url (str, optional): New source URL for the quote. Defaults to None.

        Returns:
            Quote | None: The updated quote, or None if no quote has that id.
        """
        quote = self.session.get(Quote, quote_id)
        if quote is None:
            return None
        changes = {
            "quote_text": quote_text,
            "character_id": character_id,
            "source_url": source_url,
        }
        for field, value in changes.items():
            if value is not None:
                setattr(quote, field, value)
        return quote

    # --- Delete Method ---------
    def delete_quote_by_id(self, quote_id: int) -> Quote | None:
        """Delete a quote by id.

        Finds the quote with the given id and marks it for deletion. When
        the service layer commits, the database also deletes the quote's
        citations through ON DELETE CASCADE.

        Args:
            quote_id (int): Id of the quote to delete.

        Returns:
            Quote | None: The deleted quote, or None if no quote has that id.
        """
        quote = self.session.get(Quote, quote_id)
        if quote is None:
            return None
        self.session.delete(quote)
        return quote
