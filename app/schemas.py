from pydantic import BaseModel

class ProductoType(BaseModel):
    id : str | None = None
    nombre : str
    descripcion : str
    imagen : str
    precio : float
    stock : int