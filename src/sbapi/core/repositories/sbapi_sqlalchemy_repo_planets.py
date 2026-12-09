"""
SQLAlchemy repository for the planets table.
This repository contains the ORM queries for the planets table.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from sbapi.core.models import Planet


class PlanetRepository:
    """database queries for the planets table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # READ
    def get_planet_by_id(self, planet_id: int) -> Planet | None:
        """Get a planet by id.

        Queries the database for a single planet by its primary key.

        Args:
            planet_id (int): Id of the planet to retrieve.

        Returns:
            Planet | None: The matching planet, or None if no planet has that id.
        """
        return self.session.get(Planet, planet_id)

    # READ
    def get_planet_by_name(self, planet_name: str) -> Planet | None:
        """Get a planet by name, ignoring case and extra surrounding spaces.

        Queries the database for a planet whose name matches the given
        name after trimming surrounding spaces and ignoring case.
        If more than one planet matches, the one with the lowest id is returned.

        Args:
            planet_name (str): Name of the planet to retrieve.

        Returns:
            Planet | None: The matching planet, or None if no planet has that name.
        """
        return self.session.scalar(
            select(Planet)
            .where(func.lower(Planet.name) == planet_name.strip().lower())
            .order_by(Planet.id)
            .limit(1)
        )

    # READ
    def list_planet_by_name(self, limit: int = 10, offset: int = 0) -> list[Planet]:
        """List planets sorted by name, one page at a time.

        Queries the database for planets ordered by name returning
        a list of retrieved planets.

        Args:
            limit (int, optional): Number of planets to return. Defaults to 10.
            offset (int, optional): Number of planets to skip from the beginning. Defaults to 0.

        Returns:
            list[Planet]: List of planets.
        """
        statement = select(Planet).order_by(Planet.name, Planet.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))

    # READ
    def list_planet_by_id(self, limit: int = 10, offset: int = 0) -> list[Planet]:
        """List planets sorted by id, one page at a time.

        Queries the database for planets ordered by id returning
        a list of retrieved planets.

        Args:
            limit (int, optional): Number of planets to return. Defaults to 10.
            offset (int, optional): Number of planets to skip from the beginning. Defaults to 0.

        Returns:
            list[Planet]: List of planets.
        """
        statement = select(Planet).order_by(Planet.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
