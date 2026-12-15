"""
SQLAlchemy repository for the actors table.
This repository contains the ORM queries for the actors table.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from sbapi.core.models import Actor


class ActorRepository:
    """Database queries for the actors table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # --- Read Method ---------
    def get_actor_by_id(self, actor_id: int) -> Actor | None:
        """Get an actor by id.

        Queries the database for a single actor by its primary key.

        Args:
            actor_id (int): Id of the actor to retrieve.

        Returns:
            Actor | None: The matching actor, or None if no actor has that id.
        """
        return self.session.get(Actor, actor_id)

    # --- Read Method ---------
    def get_actor_by_name(
        self, actor_name: str
        ) -> Actor | None:
        """Get an actor by name, ignoring case and extra surrounding spaces.

        Queries the database for an actor whose name matches the given
        name after trimming surrounding spaces and ignoring case.

        Args:
            actor_name (str): Name of the actor to retrieve.

        Returns:
            Actor | None: The matching actor, or None if no actor has that name.
        """
        return self.session.scalar(
            select(Actor).where(
                func.lower(Actor.actor_name) == actor_name.strip().lower()
            )
        )

    # --- Read Method ---------
    def list_actor_by_name(
        self, limit: int = 10, offset: int = 0
    ) -> list[Actor]:
        """List actors sorted by name, one page at a time.

        Queries the database for actors ordered by name returning
        a list of retrieved actors.

        Args:
            limit (int, optional): Number of actors to return. Defaults to 10.
            offset (int, optional): Number of actors to skip from the beginning. Defaults to 0.

        Returns:
            list[Actor]: List of actors.
        """
        statement = select(Actor).order_by(Actor.actor_name).limit(limit).offset(offset)
        return list(self.session.scalars(statement))

    # --- Read Method ---------
    def list_actor_by_id(
        self, limit: int = 10, offset: int = 0
        ) -> list[Actor]:
        """List actors sorted by id, one page at a time.

        Queries the database for actors ordered by id returning
        a list of retrieved actors.

        Args:
            limit (int, optional): Number of actors to return. Defaults to 10.
            offset (int, optional): Number of actors to skip from the beginning. Defaults to 0.

        Returns:
            list[Actor]: List of actors.
        """

        statement = select(Actor).order_by(Actor.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))

    # --- Create Method ---------
    def create_actor(
        self, actor_name: str
    ) -> Actor:
        """Create an actor.

        Adds a new actor with the given name to the session. Extra
        surrounding spaces are trimmed from the name. The service layer
        decides when to commit, and the id is set once it does.

        Args:
            actor_name (str): Name of the actor to create.

        Returns:
            Actor: The new actor.
        """
        new_actor = Actor(actor_name=actor_name.strip())
        self.session.add(new_actor)
        return new_actor

    # --- Update Method ---------
    def update_actor_by_id(
        self, actor_id: int, actor_name: str
    ) -> Actor | None:
        """Update an actor's name by id.

        Finds the actor with the given id and changes its name in place,
        so its id and links to characters, citations and trivia are kept.
        Extra surrounding spaces are trimmed from the name. The service
        layer decides when to commit.

        Args:
            actor_id (int): Id of the actor to update.
            actor_name (str): New name for the actor.

        Returns:
            Actor | None: The updated actor, or None if no actor has that id.
        """
        actor = self.session.get(Actor, actor_id)
        if actor is None:
            return None
        actor.actor_name = actor_name.strip()
        return actor

    # --- Delete Method ---------
    def delete_actor_by_id(
        self, actor_id: int
    ) -> Actor | None:
        """Delete an actor by id.

        Finds the actor with the given id and marks it for deletion. When
        the service layer commits, the database also deletes the actor's
        character links, citations and trivia through ON DELETE CASCADE.

        Args:
            actor_id (int): Id of the actor to delete.

        Returns:
            Actor | None: The deleted actor, or None if no actor has that id.
        """
        actor = self.session.get(Actor, actor_id)
        if actor is None:
            return None
        self.session.delete(actor)
        return actor
