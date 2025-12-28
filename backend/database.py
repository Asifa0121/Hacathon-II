"""
Database configuration and setup for the Todo App Phase II.
Handles Neon PostgreSQL connection and SQLModel setup.
"""
from sqlmodel import create_engine, Session, SQLAutoDdl
from sqlalchemy import create_engine as sqlalchemy_create_engine
from models import User, Task
import os
from typing import Generator


# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/todo_app")

# Create engine
engine = sqlalchemy_create_engine(DATABASE_URL)


def create_db_and_tables():
    """Create database tables if they don't exist."""
    from models import User, Task
    from sqlmodel import SQLModel
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    """Get database session for dependency injection."""
    with Session(engine) as session:
        yield session