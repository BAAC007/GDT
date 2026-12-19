# Database es para la configuración con la base de datos.

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Creamos el archivo sqlite local llamado "tareas.db"
SQLALCHEMY_DATABASE_URL = "sqlite:///./tareas.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()