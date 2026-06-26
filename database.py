# this will connect mysql and python 
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from dotenv import load_dotenv
import os

load_dotenv()

DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_HOST=os.getenv("DB_HOST")
DB_NAME=os.getenv("DB_NAME")

database_url=(
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
)

# mysql+pymysql://root:YOUR_PASSWORD@localhost/pdf_chatbot
# connects FASTAPI and mysql and every query goes through this engine
engine=create_engine(database_url)

# session is created everytime fastapi wants to create ,retrieve or update data
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# to create table 
Base = declarative_base()
# using this function -fastapi can talk to database
# it will open a session ->run query ->close session
def get_db():
    db = SessionLocal()
    # calls and opens a session

    # open session ->talk and then close
    try:
        yield db

    finally:
        db.close()
