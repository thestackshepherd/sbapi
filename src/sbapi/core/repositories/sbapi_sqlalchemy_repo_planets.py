"""
SQLAlchemy repository for the planets table (planets, moons, and stations).

Wraps a Session handed in by the caller and never opens or commits one itself.
Write methods flush so generated ids are available; the caller commits. See
sbapi_sqlalchemy_repo_actors.py for the pattern.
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
        """Get a single planet by primary key.

        Args:
            planet_id: the planet's id.

        Returns:
            Planet | None: the matching planet, or None if no row has this id.
        """
        return self.session.get(Planet, planet_id)

    # READ
    def get_planet_by_name(self, planet_name: str) -> Planet | None:
        """Get a single planet by name.

        Matching ignores case and leading/trailing whitespace. Names are not
        unique in the schema; if several rows match, the lowest id wins.

        Args:
            planet_name: the planet's name, e.g. "Druidia".

        Returns:
            Planet | None: the matching planet, or None if no name matches.
        """
        return self.session.scalar(
            select(Planet)
            .where(func.lower(Planet.name) == planet_name.strip().lower())
            .order_by(Planet.id)
            .limit(1)
        )

    # READ
    def list_planet_by_name(self, limit: int = 10, offset: int = 0) -> list[Planet]:
        """List a page of planets ordered by name.

        Args:
            limit: maximum number of planets to return.
            offset: number of planets to skip before the page starts.

        Returns:
            list[Planet]: the page of planets; empty if the offset is past the end.
        """
        statement = select(Planet).order_by(Planet.name, Planet.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))

    # READ
    def list_planet_by_id(self, limit: int = 10, offset: int = 0) -> list[Planet]:
        """List a page of planets ordered by id.

        Args:
            limit: maximum number of planets to return.
            offset: number of planets to skip before the page starts.

        Returns:
            list[Planet]: the page of planets; empty if the offset is past the end.
        """
        statement = select(Planet).order_by(Planet.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
