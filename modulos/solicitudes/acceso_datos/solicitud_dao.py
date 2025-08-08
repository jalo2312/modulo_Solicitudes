
from modulos.solicitudes.acceso_datos.solicitud_dto import SolicitudDTO
from modulos.solicitudes.acceso_datos.conexion import SolicitudDB

conn = SolicitudDB().obtener_conexion()

class solicitudDAOMySQL:
    def guardar(self, solicitud_dto):
        with conn.cursor() as cursor:
            sql = "INSERT INTO solicitudes (nombre,descripcion, direccion, ubicacion, longitud, latitud, fecha_solicitud) VALUES (%s, %s, %s,%s,%s,%s,%s)"
            cursor.execute(sql, (solicitud_dto.nombre,solicitud_dto.descripcion, solicitud_dto.direccion, solicitud_dto.ubicacion, solicitud_dto.longitud, solicitud_dto.latitud, solicitud_dto.fecha_solicitud))
        conn.commit()

    def obtener_todos(self):
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, nombre , descripcion, direccion, ubicacion, longitud, latitud, fecha_solicitud FROM solicitudes")
            rows = cursor.fetchall()
        return [SolicitudDTO(id=row[0], nombre=row[1], descripcion=row[2], direccion=row[3], ubicacion=row[4], longitud=row[5], latitud=row[6], fecha_solicitud=row[7]) for row in rows]

    def obtener_por_id(self, id):
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, nombre ,descripcion, direccion, ubicacion, longitud, latitud, fecha_solicitud FROM solicitudes WHERE id = %s", (id,))
            row = cursor.fetchone()
        if row:
            return SolicitudDTO(id=row[0], nombre=row[1] ,descripcion=row[2], direccion=row[3], ubicacion=row[4], longitud=row[5], latitud=row[6], fecha_solicitud=row[7])
        return None

    def actualizar(self, solicitud_dto):
        with conn.cursor() as cursor:
            sql = "UPDATE solicitudes SET nombre=%s ,descripcion = %s, direccion = %s, ubicacion = %s, longitud = %s, latitud = %s, fecha_solicitud = %s WHERE id = %s"
            cursor.execute(sql, (solicitud_dto.nombre,solicitud_dto.descripcion, solicitud_dto.direccion, solicitud_dto.ubicacion, solicitud_dto.longitud, solicitud_dto.latitud, solicitud_dto.fecha_solicitud, solicitud_dto.id))
        conn.commit()

    def eliminar(self, id):
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM solicitudes WHERE id = %s", (id,))
        conn.commit()

class SolicitudDAOPostgres:
    def guardar(self, solicitud_dto):
        with conn.cursor() as cursor:
            sql = "INSERT INTO solicitudes (nombre,descripcion, direccion, ubicacion, longitud, latitud, fecha_solicitud) VALUES (%s, %s, %s,%s,%s,%s,%s)"
            cursor.execute(sql, (solicitud_dto.nombre,solicitud_dto.descripcion, solicitud_dto.direccion, solicitud_dto.ubicacion, solicitud_dto.longitud, solicitud_dto.latitud, solicitud_dto.fecha_solicitud))
        conn.commit()

    def obtener_todos(self):
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, nombre , descripcion, direccion, ubicacion, longitud, latitud, fecha_solicitud FROM solicitudes")
            rows = cursor.fetchall()
        return [SolicitudDTO(id=row[0], nombre=row[1], descripcion=row[2], direccion=row[3], ubicacion=row[4], longitud=row[5], latitud=row[6], fecha_solicitud=row[7]) for row in rows]

    def obtener_por_id(self, id):
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, nombre ,descripcion, direccion, ubicacion, longitud, latitud, fecha_solicitud FROM solicitudes WHERE id = %s", (id,))
            row = cursor.fetchone()
        if row:
            return SolicitudDTO(id=row[0], nombre=row[1] ,descripcion=row[2], direccion=row[3], ubicacion=row[4], longitud=row[5], latitud=row[6], fecha_solicitud=row[7])
        return None

    def actualizar(self, solicitud_dto):
        with conn.cursor() as cursor:
            sql = "UPDATE solicitudes SET nombre=%s ,descripcion = %s, direccion = %s, ubicacion = %s, longitud = %s, latitud = %s, fecha_solicitud = %s WHERE id = %s"
            cursor.execute(sql, (solicitud_dto.nombre,solicitud_dto.descripcion, solicitud_dto.direccion, solicitud_dto.ubicacion, solicitud_dto.longitud, solicitud_dto.latitud, solicitud_dto.fecha_solicitud, solicitud_dto.id))
        conn.commit()

    def eliminar(self, id):
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM solicitudes WHERE id = %s", (id,))
        conn.commit()