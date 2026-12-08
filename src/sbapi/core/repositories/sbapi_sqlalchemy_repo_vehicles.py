"""
SQLAlchemy repository for the vehicles and vehicle_crew tables (ships and crews).

Wraps a Session handed in by the caller and never opens or commits one itself.
Write methods flush so generated ids are available; the caller commits. See
sbapi_sqlalchemy_repo_actors.py for the pattern.
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from sbapi.core.models import Vehicle


class VehicleRepository:
    """database queries for the vehicles table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # READ
    def get_vehicle_by_id(self, vehicle_id: int) -> Vehicle | None:
        """Get a single vehicle by primary key.

        Args:
            vehicle_id: the vehicle's id.

        Returns:
            Vehicle | None: the matching vehicle, or None if no row has this id.
        """
        return self.session.get(Vehicle, vehicle_id)

    # READ
    def get_vehicle_by_name(self, vehicle_name: str) -> Vehicle | None:
        """Get a single vehicle by name.

        Matching ignores case and leading/trailing whitespace. Names are not
        unique in the schema; if several rows match, the lowest id wins.

        Args:
            vehicle_name: the vehicle's name, e.g. "Eagle 5".

        Returns:
            Vehicle | None: the matching vehicle, or None if no name matches.
        """
        return self.session.scalar(
            select(Vehicle)
            .where(func.lower(Vehicle.vehicle_name) == vehicle_name.strip().lower())
            .order_by(Vehicle.id)
            .limit(1)
        )

    # READ
    def list_vehicle_by_name(self, limit: int = 10, offset: int = 0) -> list[Vehicle]:
        """List a page of vehicles ordered by vehicle_name.

        Args:
            limit: maximum number of vehicles to return.
            offset: number of vehicles to skip before the page starts.

        Returns:
            list[Vehicle]: the page of vehicles; empty if the offset is past the end.
        """
        statement = select(Vehicle).order_by(Vehicle.vehicle_name, Vehicle.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))

    # READ
    def list_vehicle_by_id(self, limit: int = 10, offset: int = 0) -> list[Vehicle]:
        """List a page of vehicles ordered by id.

        Args:
            limit: maximum number of vehicles to return.
            offset: number of vehicles to skip before the page starts.

        Returns:
            list[Vehicle]: the page of vehicles; empty if the offset is past the end.
        """
        statement = select(Vehicle).order_by(Vehicle.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))


class VehicleCrewRepository:
    """database queries for the vehicle_crew table"""

    def __init__(self, session: Session) -> None:
        self.session = session
