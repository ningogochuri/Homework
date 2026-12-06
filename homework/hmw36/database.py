from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker



engine = create_engine(
    'postgresql+psycopg2://postgres:46524701@localhost:5432/library_db'
)



class Base(DeclarativeBase):
    pass

Session = sessionmaker(bind=engine)
session = Session()