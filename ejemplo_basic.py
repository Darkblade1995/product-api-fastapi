from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List


app = FastAPI()

class Producto(BaseModel):
    nombre: str
    precio: float
    disponible: bool = True
    tags: List[str] = []
    descripcion : Optional[str] = None

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a mi API"}



@app.post("/productos")
async def crear_producto(producto: Producto):
    #Aqui normalmente guardariamos el producto en una base de datos
    return {"mensaje": "Producto creado", "producto": producto}