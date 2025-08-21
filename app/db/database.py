import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the DATABASE_URL from the environment
DATABASE_URL = os.getenv("DATABASE_URL")


from sqlalchemy import create_engine #Creates a connection to the database.
from sqlalchemy.ext.declarative import declarative_base #Defines the structure of database tables using Python classes.
from sqlalchemy.orm import sessionmaker #Manages database transactions and queries.


# Create the database engine
engine = create_engine(DATABASE_URL)

# Create a session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()