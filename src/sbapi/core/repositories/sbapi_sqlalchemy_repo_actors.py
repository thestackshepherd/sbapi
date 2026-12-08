"""
SQLAlchemy repository for the actors table.
This repository contains the ORM queries for the actors table.
Service layer commits and owns data manipulation & decides when to commit.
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
        """Get an actor by id."""
        return self.session.get(Actor, actor_id)

    # READ
    def get_actor_by_name(
        self, actor_name: str
        ) -> Actor | None:
        """Get an actor by name, ignoring case and extra surrounding spaces."""
        return self.session.scalar(
            select(Actor).where(
                func.lower(Actor.actor_name) == actor_name.strip().lower()
            )
        )

    # READ
    def list_actor_by_name(
        self, limit: int = 10, offset: int = 0
    ) -> list[Actor]:
        """List actors sorted by name, one page at a time."""
        statement = select(Actor).order_by(Actor.actor_name).limit(limit).offset(offset)
        return list(self.session.scalars(statement))

    # READ
    def list_actor_by_id(
        self, limit: int = 10, offset: int = 0
        ) -> list[Actor]:
        """List actors sorted by id, one page at a time."""
        statement = select(Actor).order_by(Actor.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
