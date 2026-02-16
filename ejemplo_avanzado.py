from pydantic import BaseModel, Field, EmailStr, field_validator
from fastapi import FastAPI, HTTPException
import re

app = FastAPI()


class Usuario(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    edad: int = Field(..., gt=0, lt=120)
    codigo_postal: str

    @field_validator('codigo_postal')
    def validar_codigo_postal(cls, v):
        if not re.match(r'^\d{5}$', v):
            raise ValueError('El codigo postal debe tener 5 digitos')       
        return v

@app.post("/usuarios")
def crear_usuario(usuario: Usuario):
    # Aqui ya llega el objeto valido
    return {
        "mensaje": "Usuario creado exitosamente",
        "datos": usuario
    }
        