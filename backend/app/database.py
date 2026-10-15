import os 
from pathlib import Path

from dotenv import load_dotenv 
from sqlalchemy import URL, create_engine

from sqlalchemy.orm import Session 

load_dotenv(Path(__file__).resolve().parents[1]/".env")

DATABASE_URL = URL.create(
    "postgresql+psycopg", 
    username=os.environ["DB_USER"], 
    password=os.environ["DB_PASSWORD"], 
    host=os.getenv("DB_HOST", "localhost"), 
    port=int(os.getenv("DB_PORT", "5432")), 
    database=os.environ["DB_NAME"], 
)

engine = create_engine(DATABASE_URL)

def get_db(): 
    with Session(engine) as session: 
        yield session   