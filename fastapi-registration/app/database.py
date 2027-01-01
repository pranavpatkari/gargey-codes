"""Database setup: one engine for the app, one session per request."""
from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import get_settings

settings = get_settings()

# The engine manages the connection pool. check_same_thread=False is needed only for SQLite,
# because FastAPI may use a session from a different thread than the one that created it.
connect_args = {"check_same_thread": False} if settings.database_url.startswith("sqlite") else {}
engine = create_engine(settings.database_url, connect_args=connect_args)

# A factory that creates new Session objects. autoflush=False: we decide when to write.
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


class Base(DeclarativeBase):
    """Every ORM model inherits from this, so Base.metadata knows all the tables."""


def get_db() -> Generator[Session, None, None]:
    # A dependency with yield: the code before yield runs before the endpoint,
    # the code after yield (the finally block) runs after the response is sent.
    # Every request gets its own session, and it is always closed, even on errors.
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
