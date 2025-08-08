
class SolicitudDTO:
    def __init__(self, id=None, nombre="", descripcion="", direccion="", ubicacion="", longitud=0.0, latitud=0.0, fecha_solicitud=None):
        self.id = id
        self.nombre=nombre
        self.descripcion = descripcion
        self.direccion = direccion
        self.ubicacion = ubicacion
        self.longitud = longitud
        self.latitud = latitud
        self.fecha_solicitud = fecha_solicitud
       

    def __str__(self):
        return f"SolucitudDTO(id={{self.id}}, nombre='{{self.nombre}}',descripcion='{{self.descripcion}}', direccion='{{self.direccion}}', ubicacion='{{self.ubicacion}}', longitud={{self.longitud}}, latitud={{self.latitud}}, fecha_solicitud={{self.fecha_solicitud}})"
