import logging
from abc import ABC, abstractmethod

# Configurar logging para guardar notificaciones en archivo
logging.basicConfig(
    filename="modulos/productos/logs/notificaciones.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Observador(ABC):
    @abstractmethod
    def actualizar(self, producto):
        pass

class UsuarioNotificador(Observador):
    def actualizar(self, producto):
        mensaje = f"[Usuario] Se envió alerta al sistema por la creacion del producto: {producto.nombre}."
        print(mensaje)
        logging.info(mensaje)

class AdminNotificador(Observador):
    def actualizar(self, productos):
        mensaje = f"[Admin] Atención: Producto registrado: {productos.nombre}, con el precio: {productos.precio}."
        print(mensaje)
        logging.info(mensaje)
