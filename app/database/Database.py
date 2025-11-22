from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from . import Base

engine = create_engine("sqlite:///database.db", echo=True)
Base.metadata.create_all(engine)

session = Session(engine)