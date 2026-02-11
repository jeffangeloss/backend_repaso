from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "postgresql://productos:productos@127.0.0.1:5432/db_productos"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Se abre la conexión a la base de datos antes de la ejecución del endpoint
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()