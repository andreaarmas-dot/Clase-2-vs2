from fastapi import FastAPI
from routes.servicios import router as servicios_router
from routes.auth import router as auth_router

app = FastAPI()

@app.get("/")
def root():
    return {"mensaje": "API Veterinaria en funcionamiento"}

@app.get("/saludo")
def saludo():
    return {"mensaje": "¡Bienvenido a la API de servicios veterinarios!"}

app.include_router(servicios_router)
app.include_router(auth_router)