"""Database engine, session dependency, and table-creation helper.

Uses SQLModel (built on SQLAlchemy) with a synchronous SQLite engine.
No side effects at import time beyond engine object creation (which is lazy).
"""

import logging
from collections.abc import Generator
from pathlib import Path
from typing import Any

from sqlalchemy.engine import make_url
from sqlmodel import Session, SQLModel, create_engine

from app.core.config import settings

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Ensure the parent directory for a file-based SQLite database exists.
# SQLite creates the *file* but never its parent directory, so a nested path
# like ``sqlite:///./data/taskflow.db`` would fail on a fresh checkout.
# ---------------------------------------------------------------------------
_url = make_url(settings.DATABASE_URL)
if (
    _url.drivername.startswith("sqlite")
    and _url.database
    and _url.database != ":memory:"
):
    Path(_url.database).parent.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Engine — created once at module level (lazy; no I/O until first connect).
# ``check_same_thread`` is required for SQLite when the session may be used
# across threads (e.g. FastAPI's threadpool for sync ``def`` handlers).
# ---------------------------------------------------------------------------
connect_args: dict[str, Any] = {}
if _url.drivername.startswith("sqlite"):
    connect_args["check_same_thread"] = False

engine = create_engine(settings.DATABASE_URL, connect_args=connect_args)


# ---------------------------------------------------------------------------
# Session dependency — yields a SQLModel Session and guarantees cleanup.
# ---------------------------------------------------------------------------
def get_session() -> Generator[Session, None, None]:
    """FastAPI dependency that provides a database session per request."""
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()


# ---------------------------------------------------------------------------
# Table creation helper — called from the lifespan, NOT at import time.
# ---------------------------------------------------------------------------
def create_tables() -> None:
    """Create all tables defined by SQLModel metadata.

    Intended for SQLite / dev environments where Alembic is not used.
    """
    SQLModel.metadata.create_all(engine)
    logger.info("Database tables created / verified.")
