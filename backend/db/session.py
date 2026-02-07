from sqlalchemy import create_engine
from sqlalchemy.pool import QueuePool
from sqlmodel import Session
from config import settings
import os

# Use environment variable for database URL or default to a local SQLite for development
DATABASE_URL = settings.DATABASE_URL or os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# For PostgreSQL, we need to handle the connection differently than SQLite
if DATABASE_URL.startswith("postgres://"):
    # Convert postgres:// topostgresql:// for SQLAlchemy compatibility
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

# Create engine with connection pooling
engine = create_engine(
    DATABASE_URL, 
    poolclass=QueuePool,
    pool_size=5,
    pool_recycle=300,
    pool_pre_ping=True,
    echo=True  # Set to True for SQL debugging during development
)


def get_session():
    with Session(engine) as session:
        yield session