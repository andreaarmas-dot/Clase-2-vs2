from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

servicios_db = [
    {"nombre": "consulta", "precio": 50},
    {"nombre": "baño", "precio": 60},
    {"nombre": "corte", "precio": 100}
]

mascotas_db = []

class Servicio(BaseModel):
    nombre: str
    precio: float

class Mascota(BaseModel):
    correo: str
    nombre_mascota: str
    tipo_servicio: str
    fecha: str

@router.get("/servicios")
def listar_servicios():
    return {"servicios": servicios_db}

@router.post("/agregar-servicio")
def agregar_servicio(servicio: Servicio):
    servicios_db.append(servicio.dict())
    return {"mensaje": "Servicio agregado exitosamente", "servicio": servicio}

@router.post("/registrar-mascota")
def registrar_mascota(mascota: Mascota):
    mascotas_db.append(mascota.dict())
    return {"mensaje": "Mascota registrada exitosamente", "mascota": mascota}

@router.get("/mascotas/{correo}")
def listar_mascotas_por_dueno(correo: str):
    mascotas_filtradas = [m for m in mascotas_db if m.get("correo") == correo]
    return {
        "correo": correo,
        "mascotas": mascotas_filtradas,
        "total": len(mascotas_filtradas)
    }

@router.get("/reporte/{correo}")
def reporte_por_dueno(correo: str):
    mascotas_filtradas = [m for m in mascotas_db if m.get("correo") == correo]
    total_servicios = len(mascotas_filtradas)

    servicios_por_tipo = {}
    for mascota in mascotas_filtradas:
        tipo = mascota.get("tipo_servicio")
        servicios_por_tipo[tipo] = servicios_por_tipo.get(tipo, 0) + 1

    def obtener_precio_servicio(tipo_servicio):
        for s in servicios_db:
            if s.get("nombre") == tipo_servicio:
                return s.get("precio", 0)
        return 0

    total_gastado = sum(obtener_precio_servicio(m.get("tipo_servicio")) for m in mascotas_filtradas)

    return {
        "correo": correo,
        "total_servicios": total_servicios,
        "servicios": servicios_por_tipo,
        "total_gastado": total_gastado,
        "mascotas_registradas": mascotas_filtradas
    }

