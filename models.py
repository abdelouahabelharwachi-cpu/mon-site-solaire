import os
from typing import Generator

from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

# URL de la base de données ; Render injecte DATABASE_URL, sinon fallback SQLite local
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./sqlite.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)

# Pydantic model for création d'item
class ItemCreate:
    def __init__(self, name: str):
        self.name = name

# Dependency used by FastAPI
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Crée les tables au premier démarrage
if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
