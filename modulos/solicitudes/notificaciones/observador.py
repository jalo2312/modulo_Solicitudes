import logging
from abc import ABC, abstractmethod

# Configurar logging para guardar notificaciones en archivo
logging.basicConfig(
    filename="modulos/solicitudes/logs/notificaciones.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Observador(ABC):
    @abstractmethod
    def actualizar(self, solicitud):
        pass

class UsuarioNotificador(Observador):
    def actualizar(self, solicitud):
        mensaje = f"[Usuario] Se envió alerta al sistema por la creacion de la solicitud: {solicitud.nombre}."
        print(mensaje)
        logging.info(mensaje)

class AdminNotificador(Observador):
    def actualizar(self, solicitudes):
        mensaje = f"[Admin] Atención: Solicitud registrada: {solicitudes.nombre}."
        print(mensaje)
        logging.info(mensaje)
