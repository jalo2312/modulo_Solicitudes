from modulos.solicitudes.acceso_datos.solicitud_dao import solicitudDAOMySQL
from modulos.solicitudes.acceso_datos.dao_factory import SolicitudDAOFactory

class MySQLSolicitudDAOFactory(SolicitudDAOFactory):
    def crear_dao(self):
        return solicitudDAOMySQL()