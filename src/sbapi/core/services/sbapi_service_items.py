"""
Service layer for items, shared by the REST and MCP front ends.

Services open the session the repositories work in, and commit it when they
write.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Item
from sbapi.core.repositories import ItemRepository


class ItemService:
    """item use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db

    # --- Read Method ---------
    def get_item(self, item_id: int) -> Item | None:
        """Get an item by id.

        Args:
            item_id (int): Id of the item.

        Returns:
            Item | None: The matching item, or None if there is no such item.
        """
        with self.db.get_session() as session:
            return ItemRepository(session).get_item_by_id(item_id)

    # --- Read Method ---------
    def list_items(self, limit: int = 10, offset: int = 0) -> list[Item]:
        """List items sorted by id, one page at a time.

        Args:
            limit (int, optional): Number of items to return. Defaults to 10.
            offset (int, optional): Number of items to skip from the beginning. Defaults to 0.

        Returns:
            list[Item]: List of items.
        """
        with self.db.get_session() as session:
            return ItemRepository(session).list_item_by_id(limit, offset)

    # --- Create Method ---------
    def create_item(self, **fields) -> Item:
        """Create an item and commit it.

        Args:
            **fields: Fields accepted by ItemRepository.create_item.

        Returns:
            Item: The new item.
        """
        with self.db.get_session() as session:
            item = ItemRepository(session).create_item(**fields)
            session.commit()
            return item

    # --- Update Method ---------
    def update_item(self, item_id: int, **changes) -> Item | None:
        """Update an item by id and commit the change.

        Args:
            item_id (int): Id of the item.
            **changes: Fields accepted by ItemRepository.update_item_by_id.

        Returns:
            Item | None: The updated item, or None if there is no such item.
        """
        with self.db.get_session() as session:
            item = ItemRepository(session).update_item_by_id(item_id, **changes)
            session.commit()
            return item

    # --- Delete Method ---------
    def delete_item(self, item_id: int) -> Item | None:
        """Delete an item by id and commit the deletion.

        Args:
            item_id (int): Id of the item.

        Returns:
            Item | None: The deleted item, or None if there is no such item.
        """
        with self.db.get_session() as session:
            item = ItemRepository(session).delete_item_by_id(item_id)
            session.commit()
            return item
