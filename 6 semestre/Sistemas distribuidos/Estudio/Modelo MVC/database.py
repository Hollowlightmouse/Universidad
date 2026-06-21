from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import declarative_base 
from sqlalchemy.orm import sessionmaker

database_url = "mysql+pymysql://root:HolaMyLove@localhost:3306/SistemaDeDistribucion"

engine= create_engine(database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base=declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


