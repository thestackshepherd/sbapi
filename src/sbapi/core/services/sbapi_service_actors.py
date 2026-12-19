"""
Service layer for actors and the characters they played, shared by the REST and MCP front ends.

Services open the session the repositories work in, and commit it when they
write.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Actor, CharacterActor
from sbapi.core.repositories import ActorRepository, CharacterActorRepository


class ActorService:
    """actor use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db

    # --- Read Method ---------
    def get_actor(self, actor_id: int) -> Actor | None:
        """Get an actor by id.

        Args:
            actor_id (int): Id of the actor.

        Returns:
            Actor | None: The matching actor, or None if there is no such actor.
        """
        with self.db.get_session() as session:
            return ActorRepository(session).get_actor_by_id(actor_id)

    # --- Read Method ---------
    def list_actors(self, limit: int = 10, offset: int = 0) -> list[Actor]:
        """List actors sorted by id, one page at a time.

        Args:
            limit (int, optional): Number of actors to return. Defaults to 10.
            offset (int, optional): Number of actors to skip from the beginning. Defaults to 0.

        Returns:
            list[Actor]: List of actors.
        """
        with self.db.get_session() as session:
            return ActorRepository(session).list_actor_by_id(limit, offset)

    # --- Create Method ---------
    def create_actor(self, **fields) -> Actor:
        """Create an actor and commit it.

        Args:
            **fields: Fields accepted by ActorRepository.create_actor.

        Returns:
            Actor: The new actor.
        """
        with self.db.get_session() as session:
            actor = ActorRepository(session).create_actor(**fields)
            session.commit()
            return actor

    # --- Update Method ---------
    def update_actor(self, actor_id: int, **changes) -> Actor | None:
        """Update an actor by id and commit the change.

        Args:
            actor_id (int): Id of the actor.
            **changes: Fields accepted by ActorRepository.update_actor_by_id.

        Returns:
            Actor | None: The updated actor, or None if there is no such actor.
        """
        with self.db.get_session() as session:
            actor = ActorRepository(session).update_actor_by_id(actor_id, **changes)
            session.commit()
            return actor

    # --- Delete Method ---------
    def delete_actor(self, actor_id: int) -> Actor | None:
        """Delete an actor by id and commit the deletion.

        Args:
            actor_id (int): Id of the actor.

        Returns:
            Actor | None: The deleted actor, or None if there is no such actor.
        """
        with self.db.get_session() as session:
            actor = ActorRepository(session).delete_actor_by_id(actor_id)
            session.commit()
            return actor

    # --- Read Method ---------
    def get_character_actor(self, character_actor_id: int) -> CharacterActor | None:
        """Get a character-actor link by id.

        Args:
            character_actor_id (int): Id of the character-actor link.

        Returns:
            CharacterActor | None: The matching character-actor link, or None if there is no such character-actor link.
        """
        with self.db.get_session() as session:
            return CharacterActorRepository(session).get_character_actor_by_id(character_actor_id)

    # --- Read Method ---------
    def list_character_actors(self, limit: int = 10, offset: int = 0) -> list[CharacterActor]:
        """List character-actor links sorted by id, one page at a time.

        Args:
            limit (int, optional): Number of character-actor links to return. Defaults to 10.
            offset (int, optional): Number of character-actor links to skip from the beginning. Defaults to 0.

        Returns:
            list[CharacterActor]: List of character-actor links.
        """
        with self.db.get_session() as session:
            return CharacterActorRepository(session).list_character_actor_by_id(limit, offset)

    # --- Create Method ---------
    def create_character_actor(self, **fields) -> CharacterActor:
        """Create a character-actor link and commit it.

        Args:
            **fields: Fields accepted by CharacterActorRepository.create_character_actor.

        Returns:
            CharacterActor: The new character-actor link.
        """
        with self.db.get_session() as session:
            character_actor = CharacterActorRepository(session).create_character_actor(**fields)
            session.commit()
            return character_actor

    # --- Update Method ---------
    def update_character_actor(self, character_actor_id: int, **changes) -> CharacterActor | None:
        """Update a character-actor link by id and commit the change.

        Args:
            character_actor_id (int): Id of the character-actor link.
            **changes: Fields accepted by CharacterActorRepository.update_character_actor_by_id.

        Returns:
            CharacterActor | None: The updated character-actor link, or None if there is no such character-actor link.
        """
        with self.db.get_session() as session:
            character_actor = CharacterActorRepository(session).update_character_actor_by_id(character_actor_id, **changes)
            session.commit()
            return character_actor

    # --- Delete Method ---------
    def delete_character_actor(self, character_actor_id: int) -> CharacterActor | None:
        """Delete a character-actor link by id and commit the deletion.

        Args:
            character_actor_id (int): Id of the character-actor link.

        Returns:
            CharacterActor | None: The deleted character-actor link, or None if there is no such character-actor link.
        """
        with self.db.get_session() as session:
            character_actor = CharacterActorRepository(session).delete_character_actor_by_id(character_actor_id)
            session.commit()
            return character_actor
