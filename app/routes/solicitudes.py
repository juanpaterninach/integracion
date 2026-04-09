from fastapi import APIRouter
from app.schemas import Solicitud
from app.services.clasificador import clasificar_solicitud
from app.services.eventos import emitir_evento
from app.services.integracion import enviar_a_make
from app.services.agenda import agendar_asesoria


router = APIRouter()

@router.post("/solicitudes")
def crear_solicitud(solicitud: Solicitud):

    data = solicitud.dict()

    # Evento: solicitud creada
    emitir_evento("solicitud_creada", data)
    enviar_a_make("solicitud_creada", data)

    # Clasificación
    tipo = clasificar_solicitud(solicitud)

    emitir_evento("solicitud_clasificada", {"tipo": tipo})
    enviar_a_make("solicitud_clasificada", {"tipo": tipo})

    # 🟢 OPCIÓN A
    if tipo == "simple":
        emitir_evento("respuesta_directa_enviada", data)
        enviar_a_make("respuesta_directa_enviada", data)

        return {"mensaje": "Respuesta enviada directamente"}

    # 🔴 OPCIÓN B (NUEVO 🔥)
    else:
        emitir_evento("requiere_asesoria", data)
        enviar_a_make("requiere_asesoria", data)

        return {
            "mensaje": "La solicitud requiere asesoría. Por favor agenda una cita.",
            "requiere_agendamiento": True
        }

@router.post("/agendar")
def agendar(solicitud: Solicitud, fecha: str, hora: str):

    cita = {
        "estudiante": solicitud.estudiante,
        "correo_docente": solicitud.correo_docente,
        "correo_estudiante": solicitud.correo_estudiante,
        "descripcion": solicitud.descripcion,
        "urgencia": solicitud.urgencia,
        "curso": solicitud.curso,
        "tema": solicitud.tema,
        "fecha": fecha,
        "hora": hora
    }

    emitir_evento("asesoria_programada", cita)
    enviar_a_make("asesoria_programada", cita)

    return {
        "mensaje": "Cita agendada correctamente",
        "cita": cita
    }