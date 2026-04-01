import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

url = os.getenv("DATABASE_URL")

engine = create_engine(url)
Session = sessionmaker(bind=engine)
Base = declarative_base()