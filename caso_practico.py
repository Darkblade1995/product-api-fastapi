from typing import List, Optional
from pydantic import BaseModel, HttpUrl, field_validator, Field, EmailStr
from fastapi import FastAPI
from datetime import date
import re

app = FastAPI()

class DireccionEntrega(BaseModel):
    calle: str
    ciudad: str
    codigo_postal: str
    pais: str

    @field_validator('codigo_postal')
    def validar_codigo_postal(cls, v):
        if not re.match(r'^\d{5}$', v):
            raise ValueError('El codigo postal debe tener 5 digitos')
        return v
    

class Tarjeta(BaseModel):
    numero: str
    vencimiento: date
    cvv: str

    @field_validator('numero')
    def validar_numero_tarjeta(cls, v):
        #Eliminar espacios y guiones
        v = v.replace(' ', '').replace('-','')
        if not v.isdigit() or len(v) not in [15, 16]:
            raise ValueError('Numero de tarjeta invalido')
        return v   
        
class Usuario(BaseModel):
    nombre: str = Field(..., min_length=3)
    email: EmailStr
    telefono: Optional[str] = None
    premium: bool = False
    direcciones: List[DireccionEntrega] = []
    metodo_pago: Optional[Tarjeta] = None

    @field_validator('telefono')
    def validar_telefono(cls, v):
        if v is not None and not re.match(r'^\+\d{1,3}\d{9}$', v):
            raise ValueError('Formato de telefono invalido (ej: +37123456789)')
        return v


@app.get("/")
def inicio():
    return {"mensaje": "Ejemplo complejo funcionando bien"}


@app.post("/registro/")
async def registrar_usuario(usuario: Usuario):
    #Aqui guardariamos el usuario en la base de datos
    return{
        "mensaje": "Usuario registrado correctamente",
        "usuario": usuario
    }         

        
        