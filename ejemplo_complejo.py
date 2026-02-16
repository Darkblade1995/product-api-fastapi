from typing import List, Optional
from pydantic import BaseModel, HttpUrl, field_validator
from fastapi import FastAPI

app = FastAPI()


class Imagen(BaseModel):
    url: HttpUrl
    nombre: str


    @field_validator('nombre')
    def nombre_no_muy_largo(cls, v):
        if len(v) >100:
            raise ValueError('El nombre de la imagen no puede tener mas de 100 caracteres')
        return v
    

class Tag(BaseModel):
    id: int
    nombre: str


class Producto(BaseModel):
    nombre: str
    precio: float
    descripcion: Optional[str] = None
    impuestos: Optional[float] = None
    tags: List[Tag] = []
    imagenes: List[Imagen] = []

    def precio_con_impuestos(self) -> float:
        if self.impuestos is None:
            return self.precio
        return self.precio * (1 + self.impuestos)
    

@app.get("/")
def inicio():
    return {"mensaje": "Ejemplo complejo funcionando bien"}


@app.post("/productos/")
def crear_producto(producto: Producto):
    precio_final = producto.precio_con_impuestos()
    return {
        "mensaje": "Producto recibido correctamente",
        "producto": producto,
        "precio_con_impuestos": round(precio_final, 2)
    }

