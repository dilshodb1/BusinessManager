
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Database faylining manzili
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_URL = f"sqlite:///{BASE_DIR / 'business_manager.db'}"

# Database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Database session yaratish
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Barcha SQLAlchemy modellari uchun asosiy class
class Base(DeclarativeBase):
    pass


# Har bir API so'rovi uchun database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
