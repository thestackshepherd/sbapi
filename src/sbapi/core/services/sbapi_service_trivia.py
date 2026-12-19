"""
Service layer for trivia, shared by the REST and MCP front ends.

Services open the session the repositories work in, and commit it when they
write.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Trivia
from sbapi.core.repositories import TriviaRepository


class TriviaService:
    """trivia use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db

    # --- Read Method ---------
    def get_trivia(self, trivia_id: int) -> Trivia | None:
        """Get a trivia entry by id.

        Args:
            trivia_id (int): Id of the trivia entry.

        Returns:
            Trivia | None: The matching trivia entry, or None if there is no such trivia entry.
        """
        with self.db.get_session() as session:
            return TriviaRepository(session).get_trivia_by_id(trivia_id)

    # --- Read Method ---------
    def list_trivia_entries(self, limit: int = 10, offset: int = 0) -> list[Trivia]:
        """List trivia entries sorted by id, one page at a time.

        Args:
            limit (int, optional): Number of trivia entries to return. Defaults to 10.
            offset (int, optional): Number of trivia entries to skip from the beginning. Defaults to 0.

        Returns:
            list[Trivia]: List of trivia entries.
        """
        with self.db.get_session() as session:
            return TriviaRepository(session).list_trivia_by_id(limit, offset)

    # --- Create Method ---------
    def create_trivia(self, **fields) -> Trivia:
        """Create a trivia entry and commit it.

        Args:
            **fields: Fields accepted by TriviaRepository.create_trivia.

        Returns:
            Trivia: The new trivia entry.
        """
        with self.db.get_session() as session:
            trivia = TriviaRepository(session).create_trivia(**fields)
            session.commit()
            return trivia

    # --- Update Method ---------
    def update_trivia(self, trivia_id: int, **changes) -> Trivia | None:
        """Update a trivia entry by id and commit the change.

        Args:
            trivia_id (int): Id of the trivia entry.
            **changes: Fields accepted by TriviaRepository.update_trivia_by_id.

        Returns:
            Trivia | None: The updated trivia entry, or None if there is no such trivia entry.
        """
        with self.db.get_session() as session:
            trivia = TriviaRepository(session).update_trivia_by_id(trivia_id, **changes)
            session.commit()
            return trivia

    # --- Delete Method ---------
    def delete_trivia(self, trivia_id: int) -> Trivia | None:
        """Delete a trivia entry by id and commit the deletion.

        Args:
            trivia_id (int): Id of the trivia entry.

        Returns:
            Trivia | None: The deleted trivia entry, or None if there is no such trivia entry.
        """
        with self.db.get_session() as session:
            trivia = TriviaRepository(session).delete_trivia_by_id(trivia_id)
            session.commit()
            return trivia
