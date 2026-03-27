from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

users_db = []

class UserCredentials(BaseModel):
    correo: str
    contraseña: str

@router.post("/register")
def register(credentials: UserCredentials):
    users_db.append(credentials.dict())
    return {
        "mensaje": "Registro exitoso",
        "datos": credentials
    }

@router.post("/login")
def login(credentials: UserCredentials):
    user = next((u for u in users_db if u["correo"] == credentials.correo and u["contraseña"] == credentials.contraseña), None)
    if not user:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")
    return {
        "mensaje": "Login exitoso",
        "datos": credentials
    }
