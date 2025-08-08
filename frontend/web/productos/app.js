async function listarProductos() {
    const res = await fetch(API_BASE + ENDPOINTS.read_all);
    const data = await res.json();
    const lista = document.getElementById("listaProductos");
    lista.innerHTML = "";
    data.forEach(p => {
        const item = document.createElement("li");
        item.textContent = `ID: ${p.id} - ${p.nombre} - ${p.descripcion} - ${p.categoria} ($${p.precio})`;
        lista.appendChild(item);
    });
}

document.getElementById("formProducto").addEventListener("submit", async function(e) {
    e.preventDefault();
    const body = {
        nombre: document.getElementById("nombre").value,
        descripcion: document.getElementById("descripcion").value,
        precio: parseInt(document.getElementById("precio").value),
        categoria: document.getElementById("categoria").value
    };
    await fetch(API_BASE + ENDPOINTS.create, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(body)
    });
    alert("Producto creado.");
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
        document.getElementById("precioAccion").value = data.precio;
        document.getElementById("categoriaAccion").value = data.categoria;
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
        precio: parseInt(document.getElementById("precioAccion").value),
        categoria: document.getElementById("categoriaAccion").value
    };
    const res = await fetch(API_BASE + ENDPOINTS.update.replace("{id}", id), {
        method: "PUT",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(body)
    });
    const result = await res.json();
    alert(result.mensaje || "Producto actualizado.");
    listarProductos();
    mostrarSeccion('lista');
}

async function eliminarProducto() {
    const id = document.getElementById("idBuscar").value;
    const res = await fetch(API_BASE + ENDPOINTS.delete.replace("{id}", id), { method: "DELETE" });
    const result = await res.json();
    alert(result.mensaje || "Producto eliminado.");
    listarProductos();
    mostrarSeccion('lista');
}

function mostrarSeccion(id) {
    document.querySelectorAll(".seccion").forEach(s => s.style.display = "none");
    document.getElementById(id).style.display = "block";
}

listarProductos();
mostrarSeccion('crear');
