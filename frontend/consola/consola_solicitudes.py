import requests
import json

# Cargar configuración desde config.json
with open("modulos/solicitudes/configuracion/config.json") as f:
    config = json.load(f)

API = config["api_base"]
ENDPOINTS = config["endpoints"]

def menu():
    print("\n===== Menú Principal =====")
    print("1. Ingresar nueva solicitud")
    print("2. Listar solicitudes")
    print("3. Obtener solicitud por ID")
    print("4. Actualizar solicitud")
    print("5. Eliminar solicitud")
    print("6. Salir")
def ingresar():
    nombre=input("Nombre de la solicitud: ")
    descripcion = input("Descripcion: ")
    direccion = input("Direccion: ")
    ubicacion = input("Ubicacion: ")
    longitud = input("Longitud: ")
    latitud = input("Latitud: ")
    fecha_solicitud = input("Fecha de solicitud (YYYY-MM-DD): ")
    r = requests.post(f"{API}{ENDPOINTS['create']}", json={
        "nombre":nombre,
        "descripcion": descripcion,
        "direccion": direccion,
        "ubicacion": ubicacion,
        "longitud": float(longitud),
        "latitud": float(latitud),
        "fecha_solicitud": fecha_solicitud
    })
    print(r.json())

def listar():
    r = requests.get(f"{API}{ENDPOINTS['read_all']}")
    for c in r.json():
        print(c)

def obtener():
    id = input("ID de la solicitud: ")
    url = ENDPOINTS["read_one"].replace("{id}", id)
    r = requests.get(f"{API}{url}")
    print(r.json() if r.status_code == 200 else "Solicitud no encontrada.")

def actualizar():
    id = input("ID a actualizar: ")
    nombre= input("Nombre a actualizar: ")
    descripcion = input("Nueva descripcion: ")
    direccion = input("Nueva direccion: ")
    ubicacion = input("Nueva ubicacion: ")
    longitud = input("Nueva longitud: ")
    latitud = input("Nueva latitud: ")
    fecha_solicitud = input("Nueva fecha de solicitud (YYYY-MM-DD): ")
    url = ENDPOINTS["update"].replace("{id}", id)
    r = requests.put(f"{API}{url}", json={
        "nombre":nombre,
        "descripcion": descripcion,
        "direccion": direccion,
        "ubicacion": ubicacion,
        "longitud": float(longitud),
        "latitud": float(latitud),
        "fecha_solicitud": fecha_solicitud
    })
    print(r.json())

def eliminar():
    id = input("ID a eliminar: ")
    url = ENDPOINTS["delete"].replace("{id}", id)
    r = requests.delete(f"{API}{url}")
    print(r.json())

if __name__ == "__main__":
    while True:
        menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1": ingresar()
        elif opcion == "2": listar()
        elif opcion == "3": obtener()
        elif opcion == "4": actualizar()
        elif opcion == "5": eliminar()
        elif opcion == "6": break
        else: print("Opción inválida.")
