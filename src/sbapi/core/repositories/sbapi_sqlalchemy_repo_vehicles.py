"""
SQLAlchemy repository for the vehicles and vehicle_crew tables.
This repository contains the ORM queries for the vehicles and vehicle_crew tables.
Service layer commits and owns data manipulation & decides when to commit.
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
        """Get a vehicle by id.

        Queries the database for a single vehicle by its primary key.

        Args:
            vehicle_id (int): Id of the vehicle to retrieve.

        Returns:
            Vehicle | None: The matching vehicle, or None if no vehicle has that id.
        """
        return self.session.get(Vehicle, vehicle_id)

    # READ
    def get_vehicle_by_name(self, vehicle_name: str) -> Vehicle | None:
        """Get a vehicle by name, ignoring case and extra surrounding spaces.

        Queries the database for a vehicle whose name matches the given
        name after trimming surrounding spaces and ignoring case.
        If more than one vehicle matches, the one with the lowest id is returned.

        Args:
            vehicle_name (str): Name of the vehicle to retrieve.

        Returns:
            Vehicle | None: The matching vehicle, or None if no vehicle has that name.
        """
        return self.session.scalar(
            select(Vehicle)
            .where(func.lower(Vehicle.vehicle_name) == vehicle_name.strip().lower())
            .order_by(Vehicle.id)
            .limit(1)
        )

    # READ
    def list_vehicle_by_name(self, limit: int = 10, offset: int = 0) -> list[Vehicle]:
        """List vehicles sorted by name, one page at a time.

        Queries the database for vehicles ordered by name returning
        a list of retrieved vehicles.

        Args:
            limit (int, optional): Number of vehicles to return. Defaults to 10.
            offset (int, optional): Number of vehicles to skip from the beginning. Defaults to 0.

        Returns:
            list[Vehicle]: List of vehicles.
        """
        statement = select(Vehicle).order_by(Vehicle.vehicle_name, Vehicle.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))

    # READ
    def list_vehicle_by_id(self, limit: int = 10, offset: int = 0) -> list[Vehicle]:
        """List vehicles sorted by id, one page at a time.

        Queries the database for vehicles ordered by id returning
        a list of retrieved vehicles.

        Args:
            limit (int, optional): Number of vehicles to return. Defaults to 10.
            offset (int, optional): Number of vehicles to skip from the beginning. Defaults to 0.

        Returns:
            list[Vehicle]: List of vehicles.
        """
        statement = select(Vehicle).order_by(Vehicle.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))


class VehicleCrewRepository:
    """database queries for the vehicle_crew table"""

    def __init__(self, session: Session) -> None:
        self.session = session
