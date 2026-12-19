"""
Service layer for vehicles and their crews, shared by the REST and MCP front ends.

Services open the session the repositories work in, and commit it when they
write.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Vehicle, VehicleCrew
from sbapi.core.repositories import VehicleCrewRepository, VehicleRepository


class VehicleService:
    """vehicle use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db

    # --- Read Method ---------
    def get_vehicle(self, vehicle_id: int) -> Vehicle | None:
        """Get a vehicle by id.

        Args:
            vehicle_id (int): Id of the vehicle.

        Returns:
            Vehicle | None: The matching vehicle, or None if there is no such vehicle.
        """
        with self.db.get_session() as session:
            return VehicleRepository(session).get_vehicle_by_id(vehicle_id)

    # --- Read Method ---------
    def list_vehicles(self, limit: int = 10, offset: int = 0) -> list[Vehicle]:
        """List vehicles sorted by id, one page at a time.

        Args:
            limit (int, optional): Number of vehicles to return. Defaults to 10.
            offset (int, optional): Number of vehicles to skip from the beginning. Defaults to 0.

        Returns:
            list[Vehicle]: List of vehicles.
        """
        with self.db.get_session() as session:
            return VehicleRepository(session).list_vehicle_by_id(limit, offset)

    # --- Create Method ---------
    def create_vehicle(self, **fields) -> Vehicle:
        """Create a vehicle and commit it.

        Args:
            **fields: Fields accepted by VehicleRepository.create_vehicle.

        Returns:
            Vehicle: The new vehicle.
        """
        with self.db.get_session() as session:
            vehicle = VehicleRepository(session).create_vehicle(**fields)
            session.commit()
            return vehicle

    # --- Update Method ---------
    def update_vehicle(self, vehicle_id: int, **changes) -> Vehicle | None:
        """Update a vehicle by id and commit the change.

        Args:
            vehicle_id (int): Id of the vehicle.
            **changes: Fields accepted by VehicleRepository.update_vehicle_by_id.

        Returns:
            Vehicle | None: The updated vehicle, or None if there is no such vehicle.
        """
        with self.db.get_session() as session:
            vehicle = VehicleRepository(session).update_vehicle_by_id(vehicle_id, **changes)
            session.commit()
            return vehicle

    # --- Delete Method ---------
    def delete_vehicle(self, vehicle_id: int) -> Vehicle | None:
        """Delete a vehicle by id and commit the deletion.

        Args:
            vehicle_id (int): Id of the vehicle.

        Returns:
            Vehicle | None: The deleted vehicle, or None if there is no such vehicle.
        """
        with self.db.get_session() as session:
            vehicle = VehicleRepository(session).delete_vehicle_by_id(vehicle_id)
            session.commit()
            return vehicle

    # --- Read Method ---------
    def get_vehicle_crew(self, vehicle_id: int, character_id: int) -> VehicleCrew | None:
        """Get a crew role by id.

        Args:
            vehicle_id (int): Id of the vehicle.
            character_id (int): Id of the crew member.

        Returns:
            VehicleCrew | None: The matching crew role, or None if there is no such crew role.
        """
        with self.db.get_session() as session:
            return VehicleCrewRepository(session).get_vehicle_crew_by_id(vehicle_id, character_id)

    # --- Read Method ---------
    def list_vehicle_crews(self, limit: int = 10, offset: int = 0) -> list[VehicleCrew]:
        """List crew roles sorted by id, one page at a time.

        Args:
            limit (int, optional): Number of crew roles to return. Defaults to 10.
            offset (int, optional): Number of crew roles to skip from the beginning. Defaults to 0.

        Returns:
            list[VehicleCrew]: List of crew roles.
        """
        with self.db.get_session() as session:
            return VehicleCrewRepository(session).list_vehicle_crew_by_id(limit, offset)

    # --- Create Method ---------
    def create_vehicle_crew(self, **fields) -> VehicleCrew:
        """Create a crew role and commit it.

        Args:
            **fields: Fields accepted by VehicleCrewRepository.create_vehicle_crew.

        Returns:
            VehicleCrew: The new crew role.
        """
        with self.db.get_session() as session:
            vehicle_crew = VehicleCrewRepository(session).create_vehicle_crew(**fields)
            session.commit()
            return vehicle_crew

    # --- Update Method ---------
    def update_vehicle_crew(self, vehicle_id: int, character_id: int, **changes) -> VehicleCrew | None:
        """Update a crew role by id and commit the change.

        Args:
            vehicle_id (int): Id of the vehicle.
            character_id (int): Id of the crew member.
            **changes: Fields accepted by VehicleCrewRepository.update_vehicle_crew_by_id.

        Returns:
            VehicleCrew | None: The updated crew role, or None if there is no such crew role.
        """
        with self.db.get_session() as session:
            vehicle_crew = VehicleCrewRepository(session).update_vehicle_crew_by_id(vehicle_id, character_id, **changes)
            session.commit()
            return vehicle_crew

    # --- Delete Method ---------
    def delete_vehicle_crew(self, vehicle_id: int, character_id: int) -> VehicleCrew | None:
        """Delete a crew role by id and commit the deletion.

        Args:
            vehicle_id (int): Id of the vehicle.
            character_id (int): Id of the crew member.

        Returns:
            VehicleCrew | None: The deleted crew role, or None if there is no such crew role.
        """
        with self.db.get_session() as session:
            vehicle_crew = VehicleCrewRepository(session).delete_vehicle_crew_by_id(vehicle_id, character_id)
            session.commit()
            return vehicle_crew
