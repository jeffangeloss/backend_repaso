from sqlalchemy import Column, UUID, Double, Integer, String
from .database import Base # A mismo nivel
import uuid


class Producto(Base):
    __tablename__ = "producto"
    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=lambda : str(uuid.uuid4()),
        index=True
    )
    nombre = Column(String)
    descripcion = Column(String)
    imagen = Column(String)
    precio = Column(Double)
    stock = Column(Integer)
    