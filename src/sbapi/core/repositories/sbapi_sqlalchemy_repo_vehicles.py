"""
SQLAlchemy repository for the vehicles and vehicle_crew tables.
This repository contains the ORM queries for the vehicles and vehicle_crew tables.
Service layer commits and owns data manipulation & decides when to commit.
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from sbapi.core.models import Vehicle, VehicleCrew


class VehicleRepository:
    """Database queries for the vehicles table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # --- Read Method ---------
    def get_vehicle_by_id(self, vehicle_id: int) -> Vehicle | None:
        """Get a vehicle by id.

        Queries the database for a single vehicle by its primary key.

        Args:
            vehicle_id (int): Id of the vehicle to retrieve.

        Returns:
            Vehicle | None: The matching vehicle, or None if no vehicle has that id.
        """
        return self.session.get(Vehicle, vehicle_id)

    # --- Read Method ---------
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

    # --- Read Method ---------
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

    # --- Read Method ---------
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

    # --- Create Method ---------
    def create_vehicle(
        self,
        vehicle_name: str,
        *,
        vehicle_type: str | None = None,
        description: str | None = None,
        parody_of: str | None = None,
        image_url: str | None = None,
        source_url: str | None = None,
    ) -> Vehicle:
        """Create a vehicle.

        Adds a new vehicle with the given fields to the session. Extra
        surrounding spaces are trimmed from the name. The service layer
        decides when to commit, and the id is set once it does.

        Args:
            vehicle_name (str): Name of the vehicle to create.
            vehicle_type (str, optional): Kind of vehicle. Defaults to None.
            description (str, optional): Description of the vehicle. Defaults to None.
            parody_of (str, optional): What the vehicle parodies. Defaults to None.
            image_url (str, optional): URL of an image of the vehicle. Defaults to None.
            source_url (str, optional): URL of the source for the vehicle's data. Defaults to None.

        Returns:
            Vehicle: The new vehicle.
        """
        new_vehicle = Vehicle(
            vehicle_name=vehicle_name.strip(),
            vehicle_type=vehicle_type,
            description=description,
            parody_of=parody_of,
            image_url=image_url,
            source_url=source_url,
        )
        self.session.add(new_vehicle)
        return new_vehicle

    # --- Update Method ---------
    def update_vehicle_by_id(
        self,
        vehicle_id: int,
        *,
        vehicle_name: str | None = None,
        vehicle_type: str | None = None,
        description: str | None = None,
        parody_of: str | None = None,
        image_url: str | None = None,
        source_url: str | None = None,
    ) -> Vehicle | None:
        """Update a vehicle by id.

        Finds the vehicle with the given id and changes only the fields
        that are passed, in place, so its id and links are kept. Fields
        left as None are not changed, so a field can't be cleared here.
        Extra surrounding spaces are trimmed from the name. The service
        layer decides when to commit.

        Args:
            vehicle_id (int): Id of the vehicle to update.
            vehicle_name (str, optional): New name for the vehicle. Defaults to None.
            vehicle_type (str, optional): New kind of vehicle. Defaults to None.
            description (str, optional): New description of the vehicle. Defaults to None.
            parody_of (str, optional): New parody target of the vehicle. Defaults to None.
            image_url (str, optional): New image URL for the vehicle. Defaults to None.
            source_url (str, optional): New source URL for the vehicle's data. Defaults to None.

        Returns:
            Vehicle | None: The updated vehicle, or None if no vehicle has that id.
        """
        vehicle = self.session.get(Vehicle, vehicle_id)
        if vehicle is None:
            return None
        if vehicle_name is not None:
            vehicle.vehicle_name = vehicle_name.strip()
        changes = {
            "vehicle_type": vehicle_type,
            "description": description,
            "parody_of": parody_of,
            "image_url": image_url,
            "source_url": source_url,
        }
        for field, value in changes.items():
            if value is not None:
                setattr(vehicle, field, value)
        return vehicle

    # --- Delete Method ---------
    def delete_vehicle_by_id(self, vehicle_id: int) -> Vehicle | None:
        """Delete a vehicle by id.

        Finds the vehicle with the given id and marks it for deletion. When
        the service layer commits, the database also deletes the vehicle's
        crew roles, citations and trivia through ON DELETE CASCADE.

        Args:
            vehicle_id (int): Id of the vehicle to delete.

        Returns:
            Vehicle | None: The deleted vehicle, or None if no vehicle has that id.
        """
        vehicle = self.session.get(Vehicle, vehicle_id)
        if vehicle is None:
            return None
        self.session.delete(vehicle)
        return vehicle


class VehicleCrewRepository:
    """Database queries for the vehicle_crew table"""

    def __init__(self, session: Session) -> None:
        self.session = session

    # --- Read Method ---------
    def get_vehicle_crew_by_id(
        self, vehicle_id: int, character_id: int
    ) -> VehicleCrew | None:
        """Get a crew role by vehicle id and character id.

        Queries the database for a single crew role by its primary key,
        which is the vehicle and character pair.

        Args:
            vehicle_id (int): Id of the vehicle.
            character_id (int): Id of the crew member.

        Returns:
            VehicleCrew | None: The matching crew role, or None if that pair has none.
        """
        return self.session.get(VehicleCrew, (vehicle_id, character_id))

    # --- Read Method ---------
    def list_vehicle_crew_by_id(
        self, limit: int = 10, offset: int = 0
    ) -> list[VehicleCrew]:
        """List crew roles sorted by vehicle id then character id, one page at a time.

        Queries the database for crew roles ordered by their primary key
        returning a list of retrieved crew roles.

        Args:
            limit (int, optional): Number of crew roles to return. Defaults to 10.
            offset (int, optional): Number of crew roles to skip from the beginning. Defaults to 0.

        Returns:
            list[VehicleCrew]: List of crew roles.
        """
        statement = (
            select(VehicleCrew)
            .order_by(VehicleCrew.vehicle_id, VehicleCrew.character_id)
            .limit(limit)
            .offset(offset)
        )
        return list(self.session.scalars(statement))

    # --- Create Method ---------
    def create_vehicle_crew(
        self, vehicle_id: int, character_id: int, *, crew_role: str | None = None
    ) -> VehicleCrew:
        """Add a character to a vehicle's crew.

        Adds a new crew role with the given fields to the session. The
        database allows one role per vehicle and character pair. The
        service layer decides when to commit.

        Args:
            vehicle_id (int): Id of the vehicle.
            character_id (int): Id of the crew member.
            crew_role (str, optional): Role aboard the vehicle, e.g. pilot. Defaults to None.

        Returns:
            VehicleCrew: The new crew role.
        """
        new_crew = VehicleCrew(
            vehicle_id=vehicle_id, character_id=character_id, crew_role=crew_role
        )
        self.session.add(new_crew)
        return new_crew

    # --- Update Method ---------
    def update_vehicle_crew_by_id(
        self, vehicle_id: int, character_id: int, *, crew_role: str | None = None
    ) -> VehicleCrew | None:
        """Update a crew role by vehicle id and character id.

        Finds the crew role for the given pair and changes it in place. A
        role left as None is not changed, so it can't be cleared here. The
        service layer decides when to commit.

        Args:
            vehicle_id (int): Id of the vehicle.
            character_id (int): Id of the crew member.
            crew_role (str, optional): New role aboard the vehicle. Defaults to None.

        Returns:
            VehicleCrew | None: The updated crew role, or None if that pair has none.
        """
        crew = self.session.get(VehicleCrew, (vehicle_id, character_id))
        if crew is None:
            return None
        if crew_role is not None:
            crew.crew_role = crew_role
        return crew

    # --- Delete Method ---------
    def delete_vehicle_crew_by_id(
        self, vehicle_id: int, character_id: int
    ) -> VehicleCrew | None:
        """Delete a crew role by vehicle id and character id.

        Finds the crew role for the given pair and marks it for deletion.
        The vehicle and the character are kept. The service layer decides
        when to commit.

        Args:
            vehicle_id (int): Id of the vehicle.
            character_id (int): Id of the crew member.

        Returns:
            VehicleCrew | None: The deleted crew role, or None if that pair has none.
        """
        crew = self.session.get(VehicleCrew, (vehicle_id, character_id))
        if crew is None:
            return None
        self.session.delete(crew)
        return crew
