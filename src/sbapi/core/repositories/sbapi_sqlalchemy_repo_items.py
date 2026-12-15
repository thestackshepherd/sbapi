"""
SQLAlchemy repository for the items table.
This repository contains the ORM queries for the items table.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from sbapi.core.models import Item


class ItemRepository:
    """Database queries for the items table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # --- Read Method ---------
    def get_item_by_id(self, item_id: int) -> Item | None:
        """Get an item by id.

        Queries the database for a single item by its primary key.

        Args:
            item_id (int): Id of the item to retrieve.

        Returns:
            Item | None: The matching item, or None if no item has that id.
        """
        return self.session.get(Item, item_id)

    # --- Read Method ---------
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

    # --- Read Method ---------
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

    # --- Read Method ---------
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

    # --- Create Method ---------
    def create_item(
        self,
        item_name: str,
        item_type: str,
        *,
        description: str | None = None,
        parody_of: str | None = None,
        owner_character_id: int | None = None,
        image_url: str | None = None,
        source_url: str | None = None,
    ) -> Item:
        """Create an item.

        Adds a new item with the given fields to the session. Extra
        surrounding spaces are trimmed from the name. The service layer
        decides when to commit, and the id is set once it does.

        Args:
            item_name (str): Name of the item to create.
            item_type (str): Kind of item: weapon, artifact, tech, merchandise or other.
            description (str, optional): Description of the item. Defaults to None.
            parody_of (str, optional): What the item parodies. Defaults to None.
            owner_character_id (int, optional): Id of the character who owns the item. Defaults to None.
            image_url (str, optional): URL of an image of the item. Defaults to None.
            source_url (str, optional): URL of the source for the item's data. Defaults to None.

        Returns:
            Item: The new item.
        """
        new_item = Item(
            item_name=item_name.strip(),
            item_type=item_type,
            description=description,
            parody_of=parody_of,
            owner_character_id=owner_character_id,
            image_url=image_url,
            source_url=source_url,
        )
        self.session.add(new_item)
        return new_item

    # --- Update Method ---------
    def update_item_by_id(
        self,
        item_id: int,
        *,
        item_name: str | None = None,
        item_type: str | None = None,
        description: str | None = None,
        parody_of: str | None = None,
        owner_character_id: int | None = None,
        image_url: str | None = None,
        source_url: str | None = None,
    ) -> Item | None:
        """Update an item by id.

        Finds the item with the given id and changes only the fields
        that are passed, in place, so its id and links are kept. Fields
        left as None are not changed, so a field can't be cleared here.
        Extra surrounding spaces are trimmed from the name. The service
        layer decides when to commit.

        Args:
            item_id (int): Id of the item to update.
            item_name (str, optional): New name for the item. Defaults to None.
            item_type (str, optional): New kind of item: weapon, artifact, tech, merchandise or other. Defaults to None.
            description (str, optional): New description of the item. Defaults to None.
            parody_of (str, optional): New parody target of the item. Defaults to None.
            owner_character_id (int, optional): Id of the item's new owner. Defaults to None.
            image_url (str, optional): New image URL for the item. Defaults to None.
            source_url (str, optional): New source URL for the item's data. Defaults to None.

        Returns:
            Item | None: The updated item, or None if no item has that id.
        """
        item = self.session.get(Item, item_id)
        if item is None:
            return None
        if item_name is not None:
            item.item_name = item_name.strip()
        changes = {
            "item_type": item_type,
            "description": description,
            "parody_of": parody_of,
            "owner_character_id": owner_character_id,
            "image_url": image_url,
            "source_url": source_url,
        }
        for field, value in changes.items():
            if value is not None:
                setattr(item, field, value)
        return item

    # --- Delete Method ---------
    def delete_item_by_id(self, item_id: int) -> Item | None:
        """Delete an item by id.

        Finds the item with the given id and marks it for deletion. When
        the service layer commits, the database also deletes the item's
        citations and trivia through ON DELETE CASCADE.

        Args:
            item_id (int): Id of the item to delete.

        Returns:
            Item | None: The deleted item, or None if no item has that id.
        """
        item = self.session.get(Item, item_id)
        if item is None:
            return None
        self.session.delete(item)
        return item
