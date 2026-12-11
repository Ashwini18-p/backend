from sqlalchemy import URL, create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings 
# PostgreSQL database connection URL
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=settings.DB_USER,
    password=settings.DB_PASSWORD,
    host=settings.DB_HOST,
    port=settings.DB_PORT,
    database=settings.DB_NAME,
) 
# Create database engine
engine = create_engine(
    DATABASE_URL,
    echo=True,
) 
# Create database session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)