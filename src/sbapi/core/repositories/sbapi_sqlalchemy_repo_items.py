"""
SQLAlchemy repository for the items table.
This repository contains the ORM queries for the items table.
Service layer commits and owns data manipulation & decides when to commit.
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
        """Get an item by id.

        Queries the database for a single item by its primary key.

        Args:
            item_id (int): Id of the item to retrieve.

        Returns:
            Item | None: The matching item, or None if no item has that id.
        """
        return self.session.get(Item, item_id)

    # READ
    def get_item_by_name(self, item_name: str) -> Item | None:
        """Get an item by name, ignoring case and extra surrounding spaces.

        Queries the database for an item whose name matches the given
        name after trimming surrounding spaces and ignoring case.
        If more than one item matches, the one with the lowest id is returned.

        Args:
            item_name (str): Name of the item to retrieve.

        Returns:
            Item | None: The matching item, or None if no item has that name.
        """
        return self.session.scalar(
            select(Item)
            .where(func.lower(Item.item_name) == item_name.strip().lower())
            .order_by(Item.id)
            .limit(1)
        )

    # READ
    def list_item_by_name(self, limit: int = 10, offset: int = 0) -> list[Item]:
        """List items sorted by name, one page at a time.

        Queries the database for items ordered by name returning
        a list of retrieved items.

        Args:
            limit (int, optional): Number of items to return. Defaults to 10.
            offset (int, optional): Number of items to skip from the beginning. Defaults to 0.

        Returns:
            list[Item]: List of items.
        """
        statement = select(Item).order_by(Item.item_name, Item.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))

    # READ
    def list_item_by_id(self, limit: int = 10, offset: int = 0) -> list[Item]:
        """List items sorted by id, one page at a time.

        Queries the database for items ordered by id returning
        a list of retrieved items.

        Args:
            limit (int, optional): Number of items to return. Defaults to 10.
            offset (int, optional): Number of items to skip from the beginning. Defaults to 0.

        Returns:
            list[Item]: List of items.
        """
        statement = select(Item).order_by(Item.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
