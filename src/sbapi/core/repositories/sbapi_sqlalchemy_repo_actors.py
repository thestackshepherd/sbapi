"""
SQLAlchemy repository for the actors and character_actors tables.
This repository contains the ORM queries for the actors and character_actors tables.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from sbapi.core.models import Actor, CharacterActor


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


class CharacterActorRepository:
    """Database queries for the character_actors table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # --- Read Method ---------
    def get_character_actor_by_id(self, character_actor_id: int) -> CharacterActor | None:
        """Get a character-actor link by id.

        Queries the database for a single link by its primary key.

        Args:
            character_actor_id (int): Id of the link to retrieve.

        Returns:
            CharacterActor | None: The matching link, or None if no link has that id.
        """
        return self.session.get(CharacterActor, character_actor_id)

    # --- Read Method ---------
    def list_character_actor_by_id(
        self, limit: int = 10, offset: int = 0
    ) -> list[CharacterActor]:
        """List character-actor links sorted by id, one page at a time.

        Queries the database for links ordered by id returning
        a list of retrieved links.

        Args:
            limit (int, optional): Number of links to return. Defaults to 10.
            offset (int, optional): Number of links to skip from the beginning. Defaults to 0.

        Returns:
            list[CharacterActor]: List of links.
        """
        statement = (
            select(CharacterActor).order_by(CharacterActor.id).limit(limit).offset(offset)
        )
        return list(self.session.scalars(statement))

    # --- Create Method ---------
    def create_character_actor(
        self,
        character_id: int,
        actor_id: int,
        *,
        credit_type: str | None = None,
        notes: str | None = None,
    ) -> CharacterActor:
        """Link a character to an actor who played or voiced them.

        Adds a new link with the given fields to the session. The database
        allows one link per character and actor pair. The service layer
        decides when to commit, and the id is set once it does.

        Args:
            character_id (int): Id of the character.
            actor_id (int): Id of the actor.
            credit_type (str, optional): Kind of credit: live_action or voice. Defaults to None.
            notes (str, optional): Notes about the credit. Defaults to None.

        Returns:
            CharacterActor: The new link.
        """
        new_link = CharacterActor(
            character_id=character_id,
            actor_id=actor_id,
            credit_type=credit_type,
            notes=notes,
        )
        self.session.add(new_link)
        return new_link

    # --- Update Method ---------
    def update_character_actor_by_id(
        self,
        character_actor_id: int,
        *,
        credit_type: str | None = None,
        notes: str | None = None,
    ) -> CharacterActor | None:
        """Update a character-actor link by id.

        Finds the link with the given id and changes only the fields that
        are passed, in place. Fields left as None are not changed, so a
        field can't be cleared here. The character and actor can't be
        changed here either; delete the link and create a new one. The
        service layer decides when to commit.

        Args:
            character_actor_id (int): Id of the link to update.
            credit_type (str, optional): New kind of credit: live_action or voice. Defaults to None.
            notes (str, optional): New notes about the credit. Defaults to None.

        Returns:
            CharacterActor | None: The updated link, or None if no link has that id.
        """
        link = self.session.get(CharacterActor, character_actor_id)
        if link is None:
            return None
        changes = {
            "credit_type": credit_type,
            "notes": notes,
        }
        for field, value in changes.items():
            if value is not None:
                setattr(link, field, value)
        return link

    # --- Delete Method ---------
    def delete_character_actor_by_id(
        self, character_actor_id: int
    ) -> CharacterActor | None:
        """Delete a character-actor link by id.

        Finds the link with the given id and marks it for deletion. The
        character and the actor are kept. The service layer decides when
        to commit.

        Args:
            character_actor_id (int): Id of the link to delete.

        Returns:
            CharacterActor | None: The deleted link, or None if no link has that id.
        """
        link = self.session.get(CharacterActor, character_actor_id)
        if link is None:
            return None
        self.session.delete(link)
        return link
