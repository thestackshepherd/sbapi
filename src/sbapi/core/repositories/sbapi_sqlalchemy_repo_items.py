"""
SQLAlchemy repository for the items table (weapons, artifacts, tech, and merchandise).

Wraps a Session handed in by the caller and never opens or commits one itself.
Write methods flush so generated ids are available; the caller commits. See
sbapi_sqlalchemy_repo_actors.py for the pattern.
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from sbapi.core.models import Item


class ItemRepository:
    """database queries for the items table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # READ
    def get_item_by_id(self, item_id: int) -> Item | None:
        """Get a single item by primary key.

        Args:
            item_id: the item's id.

        Returns:
            Item | None: the matching item, or None if no row has this id.
        """
        return self.session.get(Item, item_id)

    # READ
    def get_item_by_name(self, item_name: str) -> Item | None:
        """Get a single item by name.

        Matching ignores case and leading/trailing whitespace. Names are not
        unique in the schema; if several rows match, the lowest id wins.

        Args:
            item_name: the item's name, e.g. "The Schwartz".

        Returns:
            Item | None: the matching item, or None if no name matches.
        """
        return self.session.scalar(
            select(Item)
            .where(func.lower(Item.item_name) == item_name.strip().lower())
            .order_by(Item.id)
            .limit(1)
        )

    # READ
    def list_item_by_name(self, limit: int = 10, offset: int = 0) -> list[Item]:
        """List a page of items ordered by item_name.

        Args:
            limit: maximum number of items to return.
            offset: number of items to skip before the page starts.

        Returns:
            list[Item]: the page of items; empty if the offset is past the end.
        """
        statement = select(Item).order_by(Item.item_name, Item.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))

    # READ
    def list_item_by_id(self, limit: int = 10, offset: int = 0) -> list[Item]:
        """List a page of items ordered by id.

        Args:
            limit: maximum number of items to return.
            offset: number of items to skip before the page starts.

        Returns:
            list[Item]: the page of items; empty if the offset is past the end.
        """
        statement = select(Item).order_by(Item.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
