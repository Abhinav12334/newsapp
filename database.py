# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base
import os

DATABASE_URL = "sqlite:///./news.db"

# Add check_same_thread=False for SQLite
engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Initialize database and create all tables"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")
    
def get_db_info():
    """Debug function to check database info"""
    db_path = "./news.db"
    if os.path.exists(db_path):
        size = os.path.getsize(db_path)
        print(f"Database file exists: {db_path} (Size: {size} bytes)")
    else:
        print(f"Database file does not exist: {db_path}")