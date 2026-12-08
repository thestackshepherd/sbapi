"""
Service layer for vehicles, shared by the REST and MCP front ends.
"""

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Vehicle, VehicleCrew  # noqa: F401
from sbapi.core.repositories.sbapi_sqlalchemy_repo_vehicles import (  # noqa: F401
    VehicleCrewRepository,
    VehicleRepository,
)


class VehicleService:
    """vehicle use cases"""

    def __init__(self, db: SbapiDbConnection) -> None:
        self.db = db
