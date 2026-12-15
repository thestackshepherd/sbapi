"""
SQLAlchemy repository for the planets table.
This repository contains the ORM queries for the planets table.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from sbapi.core.models import Planet


class PlanetRepository:
    """Database queries for the planets table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # --- Read Method ---------
    def get_planet_by_id(self, planet_id: int) -> Planet | None:
        """Get a planet by id.

        Queries the database for a single planet by its primary key.

        Args:
            planet_id (int): Id of the planet to retrieve.

        Returns:
            Planet | None: The matching planet, or None if no planet has that id.
        """
        return self.session.get(Planet, planet_id)

    # --- Read Method ---------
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

    # --- Read Method ---------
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

    # --- Read Method ---------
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

    # --- Create Method ---------
    def create_planet(
        self,
        name: str,
        *,
        ruler_id: str | None = None,
        planet_type: str | None = None,
        description: str | None = None,
        government: str | None = None,
        capital: str | None = None,
        parody_of: str | None = None,
    ) -> Planet:
        """Create a planet.

        Adds a new planet with the given fields to the session. Extra
        surrounding spaces are trimmed from the name. The service layer
        decides when to commit, and the id is set once it does.

        Args:
            name (str): Name of the planet to create.
            ruler_id (str, optional): Ruler of the planet. Defaults to None.
            planet_type (str, optional): Kind of planet, e.g. moon or station. Defaults to None.
            description (str, optional): Description of the planet. Defaults to None.
            government (str, optional): Government of the planet. Defaults to None.
            capital (str, optional): Capital of the planet. Defaults to None.
            parody_of (str, optional): What the planet parodies. Defaults to None.

        Returns:
            Planet: The new planet.
        """
        new_planet = Planet(
            name=name.strip(),
            ruler_id=ruler_id,
            planet_type=planet_type,
            description=description,
            government=government,
            capital=capital,
            parody_of=parody_of,
        )
        self.session.add(new_planet)
        return new_planet

    # --- Update Method ---------
    def update_planet_by_id(
        self,
        planet_id: int,
        *,
        name: str | None = None,
        ruler_id: str | None = None,
        planet_type: str | None = None,
        description: str | None = None,
        government: str | None = None,
        capital: str | None = None,
        parody_of: str | None = None,
    ) -> Planet | None:
        """Update a planet by id.

        Finds the planet with the given id and changes only the fields
        that are passed, in place, so its id and links are kept. Fields
        left as None are not changed, so a field can't be cleared here.
        Extra surrounding spaces are trimmed from the name. The service
        layer decides when to commit.

        Args:
            planet_id (int): Id of the planet to update.
            name (str, optional): New name for the planet. Defaults to None.
            ruler_id (str, optional): New ruler of the planet. Defaults to None.
            planet_type (str, optional): New kind of planet. Defaults to None.
            description (str, optional): New description of the planet. Defaults to None.
            government (str, optional): New government of the planet. Defaults to None.
            capital (str, optional): New capital of the planet. Defaults to None.
            parody_of (str, optional): New parody target of the planet. Defaults to None.

        Returns:
            Planet | None: The updated planet, or None if no planet has that id.
        """
        planet = self.session.get(Planet, planet_id)
        if planet is None:
            return None
        if name is not None:
            planet.name = name.strip()
        changes = {
            "ruler_id": ruler_id,
            "planet_type": planet_type,
            "description": description,
            "government": government,
            "capital": capital,
            "parody_of": parody_of,
        }
        for field, value in changes.items():
            if value is not None:
                setattr(planet, field, value)
        return planet

    # --- Delete Method ---------
    def delete_planet_by_id(self, planet_id: int) -> Planet | None:
        """Delete a planet by id.

        Finds the planet with the given id and marks it for deletion. When
        the service layer commits, the database also deletes the planet's
        citations and trivia through ON DELETE CASCADE, and clears the
        homeworld of any character from it through ON DELETE SET NULL.

        Args:
            planet_id (int): Id of the planet to delete.

        Returns:
            Planet | None: The deleted planet, or None if no planet has that id.
        """
        planet = self.session.get(Planet, planet_id)
        if planet is None:
            return None
        self.session.delete(planet)
        return planet
