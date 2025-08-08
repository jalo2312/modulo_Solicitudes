import tkinter as tk
from tkinter import ttk, messagebox
import requests
import json

# Cargar configuración desde config.json
with open("modulos/solicitudes/configuracion/config.json") as f:
    config = json.load(f)

API = config["api_base"]
ENDPOINTS = config["endpoints"]

def recargar_datos():
    for item in tree.get_children():
        tree.delete(item)
    try:
        r = requests.get(API + ENDPOINTS["read_all"])
        if r.status_code == 200:
            for c in r.json():
                tree.insert("", "end", values=(
                    c["id"], c["nombre"], c["descripcion"], c["direccion"],
                    c["ubicacion"], c["longitud"], c["latitud"], c["fecha_solicitud"]
                ))
    except Exception as e:
        messagebox.showerror("Error", str(e))

def crear_Solicitud():
    dialogo_solicitud("Crear nueva solicitud")

def editar_solicitud():
    seleccionado = tree.focus()
    if not seleccionado:
        messagebox.showwarning("Seleccionar", "Seleccione una solicitud.")
        return
    valores = tree.item(seleccionado, "values")
    dialogo_solicitud("Editar solicitud", valores)

def eliminar_Solicitud():
    seleccionado = tree.focus()
    if not seleccionado:
        messagebox.showwarning("Seleccionar", "Seleccione una solicitud.")
        return
    id_sol = tree.item(seleccionado, "values")[0]
    if messagebox.askyesno("Eliminar", "¿Seguro que desea eliminar esta solicitud?"):
        try:
            r = requests.delete(API + ENDPOINTS["delete"].replace("{id}", str(id_sol)))
            if r.status_code == 200:
                recargar_datos()
                messagebox.showinfo("Éxito", "Solicitud eliminada.")
            else:
                messagebox.showerror("Error", r.text)
        except Exception as e:
            messagebox.showerror("Error", str(e))

def dialogo_solicitud(titulo, datos=None):
    ventana = tk.Toplevel(root)
    ventana.title(titulo)

    tk.Label(ventana, text="Nombre:").grid(row=0, column=0)
    nombre = tk.Entry(ventana)
    nombre.grid(row=0, column=1)

    tk.Label(ventana, text="Descripcion:").grid(row=1, column=0)
    descripcion = tk.Entry(ventana)
    descripcion.grid(row=1, column=1)

    tk.Label(ventana, text="Direccion:").grid(row=2, column=0)
    direccion = tk.Entry(ventana)
    direccion.grid(row=2, column=1)

    tk.Label(ventana, text="Ubicacion:").grid(row=3, column=0)
    ubicacion = tk.Entry(ventana)
    ubicacion.grid(row=3, column=1)

    tk.Label(ventana, text="Longitud:").grid(row=4, column=0)
    longitud = tk.Entry(ventana)
    longitud.grid(row=4, column=1)

    tk.Label(ventana, text="Latitud:").grid(row=5, column=0)
    latitud = tk.Entry(ventana)
    latitud.grid(row=5, column=1)

    tk.Label(ventana, text="Fecha Solicitud:").grid(row=6, column=0)
    fecha_solicitud = tk.Entry(ventana)
    fecha_solicitud.grid(row=6, column=1)
    
    if datos:
        id_sol, nombre_val, descrip_val, direccion_val, ubicacion_val, longitud_val, latitud_val,fecha_solicitud_val = datos
        nombre.insert(0, nombre_val)
        descripcion.insert(0, descrip_val)
        direccion.insert(0, direccion_val)
        ubicacion.insert(0, ubicacion_val)
        longitud.insert(0, longitud_val)
        latitud.insert(0, latitud_val)
        fecha_solicitud.insert(0, fecha_solicitud_val)

    def guardar():
        payload = {
            "nombre": nombre.get(),
            "descripcion": descripcion.get(),
            "direccion": direccion.get(),
            "ubicacion": ubicacion.get(),
            "longitud": float(longitud.get()),
            "latitud": float(latitud.get()),
            "fecha_solicitud": fecha_solicitud.get()
        }
        try:
            if datos:
                r = requests.put(API + ENDPOINTS["update"].replace("{id}", str(id_sol)), json=payload)
            else:
                r = requests.post(API + ENDPOINTS["create"], json=payload)
            if r.status_code in [200, 201]:
                recargar_datos()
                ventana.destroy()
                messagebox.showinfo("Éxito", "Operación exitosa.")
            else:
                messagebox.showerror("Error", r.text)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(ventana, text="Guardar", command=guardar).grid(row=7, columnspan=2)

# Ventana principal
root = tk.Tk()
root.title("Gestión de Solicitudes")

# Tabla
cols = ("ID", "Nombre", "Descripcion", "Direccion", "Ubicacion", "Longitud", "Latitud", "Fecha Solicitud")
tree = ttk.Treeview(root, columns=cols, show="headings")
for col in cols:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=150)
tree.pack(fill="both", expand=True, padx=10, pady=10)

# Botones CRUD
botonera = tk.Frame(root)
botonera.pack(pady=10)

tk.Button(botonera, text="Nuevo", command=crear_Solicitud).pack(side="left", padx=5)
tk.Button(botonera, text="Editar", command=editar_solicitud).pack(side="left", padx=5)
tk.Button(botonera, text="Eliminar", command=eliminar_Solicitud).pack(side="left", padx=5)
tk.Button(botonera, text="Recargar", command=recargar_datos).pack(side="left", padx=5)

recargar_datos()
root.mainloop()
