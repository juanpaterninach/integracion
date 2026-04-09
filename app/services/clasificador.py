def clasificar_solicitud(solicitud):
    descripcion = solicitud.descripcion.lower()

    if len(descripcion) > 100:
        return "compleja"

    palabras_clave = ["error", "no funciona", "proyecto", "codigo"]

    for palabra in palabras_clave:
        if palabra in descripcion:
            return "compleja"

    if solicitud.urgencia == "alta":
        return "compleja"

    return "simple"