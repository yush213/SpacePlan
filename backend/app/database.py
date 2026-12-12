"""Database connection.

For development we use SQLite (a single file, spaceplan.db, no install needed).
Later you can switch to PostgreSQL by setting DATABASE_URL, for example:
    postgresql+psycopg://user:password@localhost:5432/spaceplan
"""
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./spaceplan.db")

# SQLite needs this extra setting so FastAPI can use it from different threads.
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    """All table classes in models.py inherit from this."""


def get_db():
    """Gives each request its own database session, then closes it."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
