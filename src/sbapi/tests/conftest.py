"""
Shared pytest fixtures for the model, repository, service and REST tests.

Every test that uses the database runs twice:

- sqlite: in memory, built from the ORM models. Two Postgres behaviours are
  emulated on every connection: foreign keys are enforced (ON DELETE CASCADE /
  SET NULL), and the num_nonnulls() function used by the trivia and citations
  CHECK constraints.
- postgres: a throwaway Postgres container, started once per run and loaded with
  the real schema file. It needs Docker; skip it with -m "not postgres".
"""

from pathlib import Path

import pytest
from sqlalchemy import create_engine, event, text
from sqlalchemy.orm import Session
from testcontainers.community.postgres import PostgresContainer

from sbapi.core.database.connection import SbapiDbConnection
from sbapi.core.models import Actor, Base, Character, Item, Planet, Quote, Vehicle

# Keep the image in step with compose.yaml.
POSTGRES_IMAGE = "postgres:18-alpine"
SCHEMA_FILE = (
    Path(__file__).resolve().parents[1] / "core/database/sbapi_devdb_schema.sql"
)


def _emulate_postgres(dbapi_connection, _connection_record) -> None:
    dbapi_connection.create_function(
        "num_nonnulls",
        -1,
        lambda *args: sum(arg is not None for arg in args),
        deterministic=True,
    )
    dbapi_connection.execute("PRAGMA foreign_keys=ON")


@pytest.fixture
def sqlite_engine():
    engine = create_engine("sqlite://")
    event.listen(engine, "connect", _emulate_postgres)
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()


@pytest.fixture(scope="session")
def postgres_server():
    """An engine on a Postgres container that lives for the whole test run."""
    with PostgresContainer(POSTGRES_IMAGE, driver="psycopg") as container:
        engine = create_engine(container.get_connection_url())
        with engine.begin() as connection:
            connection.exec_driver_sql(SCHEMA_FILE.read_text())
        yield engine
        engine.dispose()


@pytest.fixture
def postgres_engine(postgres_server):
    """The shared Postgres, emptied and with its ids restarted from 1."""
    tables = ", ".join(table.name for table in Base.metadata.sorted_tables)
    with postgres_server.begin() as connection:
        connection.execute(text(f"TRUNCATE {tables} RESTART IDENTITY CASCADE"))
    return postgres_server


@pytest.fixture(
    params=["sqlite", pytest.param("postgres", marks=pytest.mark.postgres)]
)
def engine(request):
    return request.getfixturevalue(f"{request.param}_engine")


@pytest.fixture
def session(engine):
    with Session(engine) as session:
        yield session


@pytest.fixture
def db(engine):
    """The app's real connection class, with its sessions pointed at the test database."""
    connection = SbapiDbConnection(
        db_username="test", db_password="test", db_host="test", db_name="test"
    )
    connection._sessionmaker.configure(bind=engine)
    return connection


def _persist(session: Session, row):
    session.add(row)
    session.commit()
    return row


@pytest.fixture
def planet(session):
    return _persist(session, Planet(name="Druidia"))


@pytest.fixture
def actor(session):
    return _persist(session, Actor(actor_name="Bill Pullman"))


@pytest.fixture
def character(session):
    return _persist(session, Character(character_name="Lone Starr"))


@pytest.fixture
def vehicle(session):
    return _persist(session, Vehicle(vehicle_name="Eagle 5"))


@pytest.fixture
def item(session):
    return _persist(session, Item(item_name="The Schwartz", item_type="other"))


@pytest.fixture
def quote(session):
    return _persist(session, Quote(quote_text="A hundred thousand spacebucks!?"))
