import json
from fastapi import APIRouter, Request, HTTPException
from modulos.solicitudes.acceso_datos.get_factory import obtener_fabrica
from modulos.solicitudes.acceso_datos.solicitud_dto import SolicitudDTO
from modulos.solicitudes.notificaciones.sujeto import SolicitudSubject
from modulos.solicitudes.notificaciones.observador import UsuarioNotificador, AdminNotificador
dao = obtener_fabrica().crear_dao()
sujeto = SolicitudSubject()
sujeto.agregar_observador(UsuarioNotificador())
sujeto.agregar_observador(AdminNotificador())
router = APIRouter()

@router.post("/")
async def crear_solicitud(req: Request):
    data = await req.json()
    solicitud = SolicitudDTO(
        nombre=data["nombre"],descripcion=data["descripcion"], direccion=data["direccion"], ubicacion=data["ubicacion"], longitud=int(data["longitud"]), latitud=int(data["latitud"]), fecha_solicitud=data["fecha_solicitud"])
    dao.guardar(solicitud)
    return {"mensaje": "solicitud almacenada correctamente."}

@router.get("/")
def obtener_solicitudes():
    return [c.__dict__ for c in dao.obtener_todos()]

@router.get("/{id}")
def obtener_solicitud(id: int):
    solicitud = dao.obtener_por_id(id)
    if not solicitud:
        raise HTTPException(status_code=404, detail="solicitud no encontrada")
    return solicitud.__dict__

@router.put("/{id}")
async def actualizar_solicitud(id: int, req: Request):
    data = await req.json()
    actualizado = SolicitudDTO(
        id=id,
        nombre=data["nombre"],
        descripcion=data["descripcion"],
        direccion=data["direccion"],
        ubicacion=data["ubicacion"],
        longitud=int(data["longitud"]),
        latitud=int(data["latitud"]),
        fecha_solicitud=data["fecha_solicitud"]
    )
    dao.actualizar(actualizado)
    return {"mensaje": "Solicitud actualizada correctamente."}
@router.delete("/{id}")
def eliminar_solicitud(id: int):
    dao.eliminar(id)
    return {"mensaje": "Solicitud eliminada correctamente."}
