"""
Service layer for planets, shared by the REST and MCP front ends.

Services open the session the repositories work in, and commit it when they
write.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Planet
from sbapi.core.repositories import PlanetRepository


class PlanetService:
    """planet use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db

    # --- Read Method ---------
    def get_planet(self, planet_id: int) -> Planet | None:
        """Get a planet by id.

        Args:
            planet_id (int): Id of the planet.

        Returns:
            Planet | None: The matching planet, or None if there is no such planet.
        """
        with self.db.get_session() as session:
            return PlanetRepository(session).get_planet_by_id(planet_id)

    # --- Read Method ---------
    def list_planets(self, limit: int = 10, offset: int = 0) -> list[Planet]:
        """List planets sorted by id, one page at a time.

        Args:
            limit (int, optional): Number of planets to return. Defaults to 10.
            offset (int, optional): Number of planets to skip from the beginning. Defaults to 0.

        Returns:
            list[Planet]: List of planets.
        """
        with self.db.get_session() as session:
            return PlanetRepository(session).list_planet_by_id(limit, offset)

    # --- Create Method ---------
    def create_planet(self, **fields) -> Planet:
        """Create a planet and commit it.

        Args:
            **fields: Fields accepted by PlanetRepository.create_planet.

        Returns:
            Planet: The new planet.
        """
        with self.db.get_session() as session:
            planet = PlanetRepository(session).create_planet(**fields)
            session.commit()
            return planet

    # --- Update Method ---------
    def update_planet(self, planet_id: int, **changes) -> Planet | None:
        """Update a planet by id and commit the change.

        Args:
            planet_id (int): Id of the planet.
            **changes: Fields accepted by PlanetRepository.update_planet_by_id.

        Returns:
            Planet | None: The updated planet, or None if there is no such planet.
        """
        with self.db.get_session() as session:
            planet = PlanetRepository(session).update_planet_by_id(planet_id, **changes)
            session.commit()
            return planet

    # --- Delete Method ---------
    def delete_planet(self, planet_id: int) -> Planet | None:
        """Delete a planet by id and commit the deletion.

        Args:
            planet_id (int): Id of the planet.

        Returns:
            Planet | None: The deleted planet, or None if there is no such planet.
        """
        with self.db.get_session() as session:
            planet = PlanetRepository(session).delete_planet_by_id(planet_id)
            session.commit()
            return planet
