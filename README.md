# sbapi

Spaceballs API (SBAPI) — a REST API for data from the 1987 film *Spaceballs*
(characters, planets, vehicles, quotes, and more).

**Status:** every table can be read and written over REST (see
[Endpoints](#endpoints)). There is no authentication yet, so don't expose the
write methods publicly. The MCP server isn't built.

## Endpoints

| Resource | Path |
|---|---|
| Actors | `/api/actors` |
| Characters | `/api/characters` |
| Planets | `/api/planets` |
| Vehicles | `/api/vehicles` |
| Items | `/api/items` |
| Quotes | `/api/quotes` |
| Trivia | `/api/trivia` |
| Citations | `/api/citations` |
| Who played whom | `/api/character-actors` |
| Who crews what | `/api/vehicle-crew` |

Each one supports `GET` and `POST` on the path, and `GET`, `PATCH` and `DELETE`
on `/<id>`. Vehicle crew rows have no id of their own, so they use
`/<vehicle_id>/<character_id>`.

- Lists return 10 rows by default. Use `?limit=` (1 to 100) and `?offset=`.
- `PATCH` changes only the fields you send, and can't set a field to null.
- Errors are JSON: `{"error": "..."}`. Bad input is a 400, a missing row a 404,
  and a duplicate or broken link a 409.

`GET /api/health` reports whether the database is reachable.

## Stack

- Python 3.15, managed with [uv](https://docs.astral.sh/uv/)
- Flask + Gunicorn, behind an nginx reverse proxy
- PostgreSQL, accessed via SQLAlchemy + psycopg
- Docker / Docker Compose for local dev
- Terraform boilerplate for AWS deployment (see `src/sbapi/infra/`)

## Project layout

```
src/sbapi/
  core/       # shared database models, repositories, and services
  rest/       # Flask REST API (controllers, app factory, Gunicorn entry)
  mcp/        # MCP server (not built yet)
  scripts/    # database populate scripts
  infra/      # Terraform for AWS, plus local nginx reverse proxy config
frontend/     # placeholder frontend served at /
```

`rest`, `mcp` and `scripts` may import from `core`. `core` never imports from
them, and they don't import from each other.

## Local development

```sh
cp .envexample .env   # fill in DB credentials if you want non-default values
uv sync
docker compose up
```

Name your env file exactly `.env`, with nothing before the dot. The app's
database connection will still pick up other names ending in `.env` (such as
`db.env`) from the project root, but `docker compose` only reads `.env`
automatically and would fall back to its default values.

This starts a Postgres container, three replicas of the Flask app (via
Gunicorn, on port 8080 inside the container; set `APP_REPLICAS` to change the
count) and an nginx proxy published on host port 8080 (`PROXY_HOST_PORT`). The
proxy serves the placeholder frontend at `/` and load-balances `/api/` across
the app replicas; the app containers publish no host ports. On first start with an empty volume, Postgres loads
`src/sbapi/core/database/sbapi_devdb_schema.sql` automatically. That file drops
and recreates every table, so after changing it you can re-run it against the
running database instead of resetting the volume (this deletes all table data;
run `docker compose up` again to reload it):

```sh
docker compose exec -T db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"' \
  < src/sbapi/core/database/sbapi_devdb_schema.sql
```

A one-off `populate` container then loads the data and exits, and the app starts
once it has finished (see [Loading data](#loading-data)).

To start over with a fresh database, use `docker compose down -v`, which deletes
the volume and everything in it, then `docker compose up`.

Check it is up (the app container also has a healthcheck on this):

```sh
curl localhost:8080/api/health        # {"status":"ok"} once the DB is reachable
curl localhost:8080/api/characters    # the first 10 characters
```

Postgres is published on `127.0.0.1` only, at `DB_HOST_PORT` (default 5432).
If port 5432 is already taken locally, set `DB_HOST_PORT` in `.env` (and
`DATABASE_PORT` to match when running the populate scripts from your machine).

## Loading data

Data comes from the film itself (its credits and script) and reference sites such
as the [Spaceballs Wiki](https://spaceballs.fandom.com) (CC BY-SA 3.0). Values
that can't be sourced are left null, never guessed.

The tables are filled by `src/sbapi/scripts/database_populate_main.py`,
installed as a console command. The data it inserts lives in the sibling
`database_populate_<table>.py` modules: `planets`, `actors`, `characters`,
`vehicles`, `items`, `quotes`, `character_actors`, `vehicle_crew`, `trivia`,
and `citations`. Link and annotation rows (character_actors, vehicle_crew,
trivia, citations, item owners, quote speakers) name the rows they point at
(e.g. `"character_name": "Lone Starr"`), and the ids are looked up when the
row is inserted.

`docker compose up` runs it on every start. After changing the data, rebuild with
`docker compose up --build`, or run it yourself from the repo root so `.env` is
found:

```sh
uv run populate   # inserts planets, actors, characters, vehicles, items, quotes,
                  # character_actors, vehicle_crew, trivia, and citations
```

The tables must already exist (see [Local development](#local-development)).
Run this way, `populate` runs on your machine and connects to the database directly over the
loopback port (`DATABASE_HOST=localhost`, `DATABASE_PORT` = `DB_HOST_PORT`),
not through the proxy.
The scripts are safe to re-run: a row whose name is already in the table is
skipped, not duplicated or updated. Link rows are skipped when the same pair
already exists, trivia and citations when the same text is already attached to
the same row, and a row whose referenced character, actor, vehicle, or item
is missing is skipped with a printed warning.

## Tests

```sh
uv run pytest                      # everything; needs Docker running
uv run pytest -m "not postgres"    # SQLite only; no Docker needed
```

Database tests run twice: on in-memory SQLite, and on a throwaway Postgres
container that [Testcontainers](https://testcontainers.com) starts, loads with
`sbapi_devdb_schema.sql`, and removes afterwards. They never touch the
`docker compose` database. GitHub Actions runs them on every pull request and on
pushes to `main`, and also checks that the Docker image builds and serves requests.

## Deployment

Terraform boilerplate for AWS lives in `src/sbapi/infra/` — see that
directory's README for the state-backend bootstrap and usage. Container
registry (ECR) and compute resources aren't defined yet.
