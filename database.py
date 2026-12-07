# database.py
# Connects the app to MySQL. The passwords and settings are NOT written here:
# they are read from the .env file, so they never end up on GitHub.

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()   # reads the values in the .env file

# Build the connection address. URL.create() safely handles special
# characters (such as @ or #) in your password.
DATABASE_URL = os.getenv("DATABASE_URL")
# The engine is the connection to MySQL.
engine = create_engine(DATABASE_URL)

# Each request gets its own session (a short conversation with the database).
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Every model class in models.py inherits from Base.
Base = declarative_base()


def get_db():
    """Give a request a database session, and close it when the request ends."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
