async function listarSolicitudes() {
    const res = await fetch(API_BASE + ENDPOINTS.read_all);
    const data = await res.json();
    console.log(data);
    const lista = document.getElementById("listaSolicitudes");
    lista.innerHTML = "";
    data.forEach(p => {
        const item = document.createElement("li");
        item.textContent = `ID: ${p.id} - ${p.nombre} - ${p.descripcion} - ${p.direccion} - ${p.ubicacion} - ${p.longitud} - ${p.latitud} - (${p.fecha_solicitud})`;
        lista.appendChild(item);
    });
}

document.getElementById("formSolicitud").addEventListener("submit", async function(e) {
    e.preventDefault();
    const body = {
        nombre: document.getElementById("nombre").value,
        descripcion: document.getElementById("descripcion").value,
        direccion: document.getElementById("direccion").value,
        ubicacion: document.getElementById("ubicacion").value,
        longitud: parseFloat(document.getElementById("longitud").value),
        latitud: parseFloat(document.getElementById("latitud").value),
        fecha_solicitud: document.getElementById("fecha_solicitud").value
    };
    await fetch(API_BASE + ENDPOINTS.create, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(body)
    });
    alert("Solicitud creada.");
    listarProductos();
    mostrarSeccion('lista');
});

async function buscarProducto() {
    const id = document.getElementById("idBuscar").value;
    const res = await fetch(API_BASE + ENDPOINTS.read_one.replace("{id}", id));
    if (res.ok) {
        const data = await res.json();
        document.getElementById("nombreAccion").value = data.nombre;
        document.getElementById("descripcionAccion").value = data.descripcion;
        document.getElementById("direccionAccion").value = data.direccion;
        document.getElementById("ubicacionAccion").value = data.ubicacion;
        document.getElementById("longitudAccion").value = data.longitud;
        document.getElementById("latitudAccion").value = data.latitud;
        document.getElementById("fecha_solicitudAccion").value = data.fecha_solicitud; 
        mostrarSeccion('acciones');
        alert("Producto cargado para edición.");
    } else {
        alert("Producto no encontrado.");
    }
}

async function actualizarProducto() {
    const id = document.getElementById("idBuscar").value;
    const body = {
        nombre: document.getElementById("nombreAccion").value,
        descripcion: document.getElementById("descripcionAccion").value,
        direccion: document.getElementById("direccionAccion").value,
        ubicacion: document.getElementById("ubicacionAccion").value,
        longitud: parseFloat(document.getElementById("longitudAccion").value),
        latitud: parseFloat(document.getElementById("latitudAccion").value),
        fecha_solicitud: document.getElementById("fecha_solicitudAccion").value
    };
    const res = await fetch(API_BASE + ENDPOINTS.update.replace("{id}", id), {
        method: "PUT",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(body)
    });
    const result = await res.json();
    alert(result.mensaje || "Solicitud actualizada.");
    listarProductos();
    mostrarSeccion('lista');
}

async function eliminarProducto() {
    const id = document.getElementById("idBuscar").value;
    const res = await fetch(API_BASE + ENDPOINTS.delete.replace("{id}", id), { method: "DELETE" });
    const result = await res.json();
    alert(result.mensaje || "Solicitud eliminada.");
    listarProductos();
    mostrarSeccion('lista');
}

function mostrarSeccion(id) {
    document.querySelectorAll(".seccion").forEach(s => s.style.display = "none");
    document.getElementById(id).style.display = "block";
}

listarSolicitudes();
mostrarSeccion('crear');

const hoy = new Date().toISOString().split('T')[0];
document.getElementById("fecha_solicitud").min = hoy;
document.getElementById("fecha_solicitudAccion").min = hoy;
