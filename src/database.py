from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Make sure this matches the URL in your alembic.ini
SQLALCHEMY_DATABASE_URL = "postgresql://bus_admin:password123@localhost/bus_tracking_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# This is the Base that Alembic is trying to import!
Base = declarative_base()