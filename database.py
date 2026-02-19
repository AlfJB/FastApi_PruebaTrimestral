from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

USER = "root"
PASSWORD = "miMvnogc71295," 
HOST = "localhost"
PORT = "3306"
DB_NAME = "fastapi_incidentes"

SQLALCHEMY_DATABASE_URL = "mysql+mysqlconnector://root:miMvnogc71295,@localhost:3306/fastapi_incidentes"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()