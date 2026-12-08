"""
Service layer for items, shared by the REST and MCP front ends.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Item  # noqa: F401
from sbapi.core.repositories import ItemRepository  # noqa: F401


class ItemService:
    """item use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db
