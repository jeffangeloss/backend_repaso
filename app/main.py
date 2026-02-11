from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .schemas import ProductoType
from .database import get_db
from .models import Producto

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"], # cualquier dominio se puede conectar
    allow_methods = ["*"], # get post delete
    allow_headers = ["*"] # cualquier cabecera que te puedan enviar
)

@app.get("/productos")
async def obtener_lista_productos(db : Session = Depends(get_db)):
    lista_productos = db.query(Producto).all()
    return {
        "msg" : "",
        "data" : lista_productos
    }

@app.post("/productos")
async def guardar_producto(producto : ProductoType, db : Session = Depends(get_db)):
    db_prod = Producto(
        nombre = producto.nombre,
        descripcion = producto.descripcion,
        imagen = producto.imagen,
        precio = producto.precio,
        stock = producto.stock
    )
    db.add(db_prod)
    db.commit()
    db.refresh(db_prod)
    return {
        "msg" : "",
        "data" : db_prod
    }

@app.put("/productos")
async def actualizar_producto(producto : ProductoType, db : Session = Depends(get_db)):
    db_query = db.query(Producto).filter(Producto.id == producto.id)
    db_prod = db_query.first()
    
    if not db_prod:
        raise HTTPException(
            status_code=400,
            detail={
                "msg": "ID de producto no existe"
            }
        )
    
    # Modificas la base de datos
    db_query.update({
        "nombre" : producto.nombre,
        "descripcion" : producto.descripcion,
        "imagen" : producto.imagen,
        "precio" : producto.precio,
        "stock" : producto.stock,
    })
    db.commit()
    
    # Se actualiza con los últimos cambios de la base de datos
    db.refresh(db_prod)
    
    return{
        "msg" : "" ,
        "data" : db_prod   
    }
    
    
@app.get("/productos/{id}")
async def obtener_producto(id : str, db : Session = Depends(get_db)):
    db_prod = db.query(Producto).filter(Producto.id == id).first()
    if not db_prod:
        raise HTTPException(
            status_code=400,
            detail={
                "msg" : "No existe producto para ese ID"
            }
        )
        
    return {
        "msg" : "",
        "data" : db_prod
    }

@app.delete("/productos/{id}")
async def eliminar_producto(id : str, db : Session = Depends(get_db)):
    db_prod = db.query(Producto).filter(Producto.id == id).first()
    
    if not db_prod:
        raise HTTPException(
            status_code=400,
            detail={
                "msg" : "No existe producto para ese ID"
            }
        )
    
    db.delete(db_prod)
    db.commit()
    return {
        "msg" : ""
    }