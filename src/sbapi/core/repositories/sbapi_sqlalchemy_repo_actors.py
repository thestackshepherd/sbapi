"""
SQLAlchemy repository for the actors table (real-world cast members).

The repository wraps a Session handed in by the caller and never opens or
commits one itself. Write methods flush so generated ids are available, and the
caller decides when to commit:

    with sbapidb_connection.get_session() as session:
        repo = ActorRepository(session)
        actor = repo.get_actor_by_name("Mel Brooks")
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from sbapi.core.models import Actor


class ActorRepository:
    """database queries for the actors table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # READ
    def get_actor_by_id(self, actor_id: int) -> Actor | None:
        """Get a single actor by primary key.

        Args:
            actor_id: the actor's id.

        Returns:
            Actor | None: the matching actor, or None if no row has this id.
        """
        return self.session.get(Actor, actor_id)

    # READ
    def get_actor_by_name(
        self, actor_name: str
        ) -> Actor | None:
        """Get a single actor by name.

        Matching ignores case and leading/trailing whitespace, so
        "  mel brooks " finds "Mel Brooks". Inner spacing must still match.

        Args:
            actor_name: the actor's name, e.g. "Mel Brooks".

        Returns:
            Actor | None: the matching actor, or None if no name matches.
        """
        return self.session.scalar(
            select(Actor).where(
                func.lower(Actor.actor_name) == actor_name.strip().lower()
            )
        )

    # READ
    def list_actor_by_name(
        self, limit: int = 10, offset: int = 0
    ) -> list[Actor] | None:
        """List a page of actors ordered by actor_name.

        Args:
            limit: maximum number of actors to return.
            offset: number of actors to skip before the page starts.

        Returns:
            list[Actor]: the page of actors; empty if the offset is past the end.
        """
        statement = select(Actor).order_by(Actor.actor_name).limit(limit).offset(offset)
        return list(self.session.scalars(statement))

    # READ
    def list_actor_by_id(
        self, limit: int = 10, offset: int = 0
        ) -> list[Actor] | None:
        """List a page of actors ordered by id.

        Args:
            limit: maximum number of actors to return.
            offset: number of actors to skip before the page starts.

        Returns:
            list[Actor]: the page of actors; empty if the offset is past the end.
        """
        statement = select(Actor).order_by(Actor.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
