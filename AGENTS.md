# AGENTS.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Overview

Backend API for a simple ticketing system built with FastAPI, SQLite, SQLAlchemy 2.x, and Pydantic 2. The main entrypoint used in practice is `app/app.py` (which mounts all routers); `app/main.py` is a minimal alternative skeleton and is not wired to the rest of the app.

The database is a local SQLite file `app.db` in the project root, managed via `SQLAlchemy` and Pydantic models.

## Environment & Setup

### Python version and dependencies

- Python 3.10+
- Dependencies pinned in `requirements.txt` (FastAPI, Uvicorn, Pydantic 2, SQLAlchemy 2, etc.).

Setup on Windows (from README):

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
# Crear tablas (inicializar BD)
python -m app.init_db
# Ejecutar servidor (modo desarrollo)
uvicorn app.app:app --reload
```

Agents should **assume a virtualenv is expected** and prefer using it in commands.

## Run / Build / Lint / Test Commands

There is no custom build system; this is a standard FastAPI app.

### Run the API (development)

```bash
# From repo root, with venv activated
uvicorn app.app:app --reload
```

The FastAPI docs UI is available at:
- `http://127.0.0.1:8000/docs`

### Initialize/reset the database

Creates the SQLite file and tables using the SQLAlchemy models in `app/models.py`.

```bash
python -m app.init_db
```

If you need to recreate the DB from scratch, delete `app.db` and re-run the command above.

### Linting / formatting

No explicit lint/format tooling or config files are present (e.g., no `ruff`, `flake8`, `black` configs). If you introduce linting or formatting, document the canonical commands here and keep them consistent with new config files.

### Tests

There is currently **no test suite or test runner configuration** (`pytest.ini`, `tests/`, etc. are absent).

If you add tests, prefer `pytest` with a `tests/` package at the repo root and update this section with:
- How to run the full test suite.
- How to run a single test file or test.

Until then, API behavior is validated manually via the FastAPI docs UI or tools like `curl` (see README examples).

## High-Level Architecture

### Package layout

- `app/`
  - `app.py`: Main FastAPI application object, CORS configuration, and router registration.
  - `main.py`: Secondary FastAPI app with only CORS setup and no routers; currently unused in the main workflow.
  - `database.py`: SQLAlchemy engine and session configuration for a local SQLite file (`app.db`), plus `Base` declarative class and the `get_db` dependency for request-scoped sessions.
  - `models.py`: SQLAlchemy ORM models for `Usuario`, `Cliente`, `Tecnico`, and `Ticket` including relationships.
  - `schemas.py`: Pydantic models (request/response DTOs) mirroring the domain objects for API I/O.
  - `crud.py`: Data-access / persistence layer implementing basic CRUD operations against the SQLAlchemy models.
  - `init_db.py`: Database initialization script used to create the schema in `app.db`.
  - `routers/`: FastAPI APIRouter definitions grouping endpoints by resource (usuarios, clientes, tecnicos, tickets).
  - `controllers/`: Thin service layer containing business logic and validations for each resource.

Top-level files:

- `requirements.txt`: Python dependencies.
- `README.md`: Spanish-language quickstart, endpoint list, and project layout.

### Request flow (per resource)

A typical request for a resource (e.g., tickets) flows through these layers:

1. **Router (`app/routers/*.py`)**
   - Defines the HTTP path, method, and Pydantic schema used for the request/response.
   - Injects a `Session` via `Depends(get_db)`.
   - Delegates to the corresponding controller function.

2. **Controller (`app/controllers/*.py`)**
   - Contains business rules and validations that go beyond plain persistence.
   - For example, `tickets_controller.create_ticket` verifies that the referenced `Cliente` and (optionally) `Tecnico` exist, raising `HTTPException` with appropriate status codes when they do not.
   - Calls into the CRUD layer once the domain-level checks pass.

3. **CRUD layer (`app/crud.py`)**
   - Contains SQLAlchemy-based operations for each entity (e.g., `create_ticket`, `list_tickets`, `update_ticket`).
   - Uses `Session` plus SQLAlchemy 2.x `select()` queries.

4. **Models (`app/models.py`)**
   - Define the actual database tables and ORM relationships.
   - `Usuario` has optional one-to-one relationships to `Cliente` and `Tecnico`.
   - `Cliente` and `Tecnico` each have one-to-many relationships to `Ticket`.

5. **Schemas (`app/schemas.py`)**
   - Pydantic models define the data shapes exposed by the API.
   - `*Create` schemas are request bodies.
   - `*Out` schemas are response models with `model_config = {"from_attributes": True}` so ORM objects can be returned directly from route handlers.

### FastAPI application & CORS

- `app/app.py` creates the main FastAPI app with metadata (`title="Sistema de Tickets", version="1.0.0"`).
- CORS is configured to allow requests from a specific frontend origin (`http://10.108.110.243:5173`).
- Routers are included here:
  - `usuarios.router`
  - `clientes.router`
  - `tecnicos.router`
  - `tickets.router`

If you change or expand the allowed frontend origins, update `allow_origins` in `app/app.py` (or replace with `[*]` for local-only dev if appropriate, but be explicit in this file).

### Database layer

- `app/database.py` configures the SQLite connection string as `sqlite:///./app.db`.
- `SessionLocal` is produced from a `sessionmaker` bound to the engine.
- `get_db()` yields a session per request and ensures it is closed in a `finally` block.
- Models in `models.py` subclass `Base` from `database.py`, so `init_db.py` can import `Base` and call `Base.metadata.create_all(engine)` (see implementation there).

### Domain model

The core entities are:

- `Usuario` (`usuarios` table)
  - Basic user metadata (`nombre`, `email`, `rol`).
  - `rol` is constrained via Pydantic pattern to one of `admin`, `tecnico`, or `cliente`.
  - One-to-one relationships with `Cliente` and `Tecnico`.

- `Cliente` (`clientes` table)
  - References a `Usuario` via `usuario_id`.
  - Owns a collection of `Ticket` instances (`tickets` relationship).

- `Tecnico` (`tecnicos` table)
  - Also references a `Usuario` via `usuario_id`.
  - Owns a collection of assigned `Ticket` instances.

- `Ticket` (`tickets` table)
  - Core support ticket with `titulo`, `descripcion`, `estado`, `prioridad`.
  - Foreign keys to `Cliente` and optionally `Tecnico`.
  - Timestamps for creation and last update (`creado_en`, `actualizado_en`).

### Routers and controllers

Each resource has a pair of modules:

- `app/routers/usuarios.py` + `app/controllers/usuarios_controller.py`
- `app/routers/clientes.py` + `app/controllers/clientes_controller.py`
- `app/routers/tecnicos.py` + `app/controllers/tecnicos_controller.py`
- `app/routers/tickets.py` + `app/controllers/tickets_controller.py`

Patterns to preserve when extending the API:

- Keep HTTP/transport-specific concerns in `routers` (paths, methods, query params, response models).
- Place domain validation and business rules in `controllers`.
- Keep database persistence logic in `crud`.

## Working with / Extending the Project

When adding new features or endpoints, follow the existing layering:

- **New entity**: define ORM model in `models.py`, Pydantic schemas in `schemas.py`, CRUD functions in `crud.py`, controller functions in `controllers/`, and a router in `routers/`.
- **New relationships or validations**: handle them in controllers, mirroring the patterns in `tickets_controller.py`.
- **CORS / app config**: centralize in `app/app.py`.

If you introduce new tooling (tests, linting, CI, etc.), update this `AGENTS.md` so future agents know the canonical commands and structure.
