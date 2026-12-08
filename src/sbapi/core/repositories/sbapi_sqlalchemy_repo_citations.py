"""
SQLAlchemy repository for the citations table (numbered sources backing an
entity's data).

Wraps a Session handed in by the caller and never opens or commits one itself.
Write methods flush so generated ids are available; the caller commits. See
sbapi_sqlalchemy_repo_actors.py for the pattern.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from sbapi.core.models import Citation


class CitationRepository:
    """database queries for the citations table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # READ
    def get_citation_by_id(self, citation_id: int) -> Citation | None:
        """Get a single citation by primary key.

        Args:
            citation_id: the citation's id.

        Returns:
            Citation | None: the matching citation, or None if no row has this id.
        """
        return self.session.get(Citation, citation_id)

    # READ
    def list_citation_by_id(self, limit: int = 10, offset: int = 0) -> list[Citation]:
        """List a page of citations ordered by id.

        Args:
            limit: maximum number of citations to return.
            offset: number of citations to skip before the page starts.

        Returns:
            list[Citation]: the page of citations; empty if the offset is past the end.
        """
        statement = select(Citation).order_by(Citation.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
