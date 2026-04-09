from pydantic import BaseModel


class Solicitud(BaseModel):
    estudiante: str
    curso: str
    tema: str
    descripcion: str
    urgencia: str
    correo_docente: str
    correo_estudiante:str
    