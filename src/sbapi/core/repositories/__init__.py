"""
sbapi repository module.
"""

from sbapi.app.repositories.sbapi_sqlalchemy_repo_actors import ActorRepository
from sbapi.app.repositories.sbapi_sqlalchemy_repo_characters import CharacterRepository
from sbapi.app.repositories.sbapi_sqlalchemy_repo_citations import CitationRepository
from sbapi.app.repositories.sbapi_sqlalchemy_repo_items import ItemRepository
from sbapi.app.repositories.sbapi_sqlalchemy_repo_planets import PlanetRepository
from sbapi.app.repositories.sbapi_sqlalchemy_repo_quotes import QuoteRepository
from sbapi.app.repositories.sbapi_sqlalchemy_repo_trivia import TriviaRepository
from sbapi.app.repositories.sbapi_sqlalchemy_repo_vehicles import VehicleRepository

__all__ = [
    "ActorRepository",
    "CharacterRepository",
    "CitationRepository",
    "ItemRepository",
    "PlanetRepository",
    "QuoteRepository",
    "TriviaRepository",
    "VehicleRepository",
]
