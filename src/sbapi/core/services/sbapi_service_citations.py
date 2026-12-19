"""
Service layer for citations, shared by the REST and MCP front ends.

Services open the session the repositories work in, and commit it when they
write.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Citation
from sbapi.core.repositories import CitationRepository


class CitationService:
    """citation use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db

    # --- Read Method ---------
    def get_citation(self, citation_id: int) -> Citation | None:
        """Get a citation by id.

        Args:
            citation_id (int): Id of the citation.

        Returns:
            Citation | None: The matching citation, or None if there is no such citation.
        """
        with self.db.get_session() as session:
            return CitationRepository(session).get_citation_by_id(citation_id)

    # --- Read Method ---------
    def list_citations(self, limit: int = 10, offset: int = 0) -> list[Citation]:
        """List citations sorted by id, one page at a time.

        Args:
            limit (int, optional): Number of citations to return. Defaults to 10.
            offset (int, optional): Number of citations to skip from the beginning. Defaults to 0.

        Returns:
            list[Citation]: List of citations.
        """
        with self.db.get_session() as session:
            return CitationRepository(session).list_citation_by_id(limit, offset)

    # --- Create Method ---------
    def create_citation(self, **fields) -> Citation:
        """Create a citation and commit it.

        Args:
            **fields: Fields accepted by CitationRepository.create_citation.

        Returns:
            Citation: The new citation.
        """
        with self.db.get_session() as session:
            citation = CitationRepository(session).create_citation(**fields)
            session.commit()
            return citation

    # --- Update Method ---------
    def update_citation(self, citation_id: int, **changes) -> Citation | None:
        """Update a citation by id and commit the change.

        Args:
            citation_id (int): Id of the citation.
            **changes: Fields accepted by CitationRepository.update_citation_by_id.

        Returns:
            Citation | None: The updated citation, or None if there is no such citation.
        """
        with self.db.get_session() as session:
            citation = CitationRepository(session).update_citation_by_id(citation_id, **changes)
            session.commit()
            return citation

    # --- Delete Method ---------
    def delete_citation(self, citation_id: int) -> Citation | None:
        """Delete a citation by id and commit the deletion.

        Args:
            citation_id (int): Id of the citation.

        Returns:
            Citation | None: The deleted citation, or None if there is no such citation.
        """
        with self.db.get_session() as session:
            citation = CitationRepository(session).delete_citation_by_id(citation_id)
            session.commit()
            return citation
