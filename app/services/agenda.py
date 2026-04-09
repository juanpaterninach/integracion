from datetime import datetime, timedelta

def agendar_asesoria(solicitud):
    # Simulación: agenda para el día siguiente
    fecha = datetime.now() + timedelta(days=1)

    cita = {
        "estudiante": solicitud.estudiante,
        "docente": solicitud.correo_docente,
        "curso": solicitud.curso,
        "tema": solicitud.tema,
        "fecha": fecha.strftime("%Y-%m-%d"),
        "hora": "10:00 AM"
    }

    return cita