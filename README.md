# Módulo de Solicitudes

Proyecto académico que implementa un sistema de gestión con tres módulos independientes — **Solicitudes**, **Productos** y **Comentarios** — construidos como servicios API separados con FastAPI, siguiendo una arquitectura por capas y aplicando los patrones de diseño **Factory Method** y **Observer**.

## Arquitectura

Cada módulo (`modulos/solicitudes`, `modulos/productos`, `modulos/comentarios`) está organizado en las mismas capas:

```
modulos/<modulo>/
├── acceso_datos/     # DAO + DTO, con Factory para elegir motor de BD (MySQL / PostgreSQL)
├── logica/           # Router de FastAPI con el CRUD del módulo
├── notificaciones/   # Patrón Observer (notifica a Usuario y Admin ante ciertos eventos)
├── configuracion/    # config.json + scripts SQL de creación de tablas
└── logs/             # Log de notificaciones
```

Cada módulo se expone a través de su propio gateway FastAPI en `gateway/`:

| Módulo | Gateway | Prefijo de rutas |
|---|---|---|
| Comentarios | `gateway/main.py` | `/comentarios` |
| Productos | `gateway/main_producto.py` | `/productos` |
| Solicitudes | `gateway/main_solicitud.py` | `/solicitud` |

> Nota: son tres apps FastAPI independientes (no un gateway unificado). Cada una se levanta y corre por separado.

### Patrones de diseño aplicados

- **Factory Method** (`dao_factory.py`, `mysql_factory.py`, `postgres_factory.py`, `get_factory.py`): permite alternar entre MySQL y PostgreSQL según el valor `db_engine` en `config.json`, sin cambiar el código de negocio.
- **Observer** (`sujeto.py`, `observador.py`): al crear un registro se notifica a `UsuarioNotificador` y `AdminNotificador`, que registran el evento en `logs/notificaciones.log`.
  - En **Productos**, se notifica cuando el precio es mayor a 1.
  - En **Comentarios**, se notifica cuando la calificación es ≤ 2 (comentario negativo).
  - En **Solicitudes**, se notifica siempre al crear.

## Frontend

Hay tres clientes distintos, uno por tipo de interfaz:

- `frontend/web/` — HTML/CSS/JS plano, con subcarpetas por módulo (`productos/`, `solicitudes/`), consumiendo la API vía `fetch`.
- `frontend/escritorio/` — clientes de escritorio en Python.
- `frontend/consola/` — clientes de línea de comandos (CLI) en Python.

## Tecnologías

- **Backend:** Python, FastAPI, Uvicorn
- **Bases de datos:** MySQL (`pymysql`) y PostgreSQL (`psycopg2`), intercambiables por configuración
- **Frontend:** HTML/CSS/JS vanilla + clientes de escritorio/consola en Python

## Requisitos

```bash
pip install -r requirements.txt
```

## Configuración

Cada módulo tiene su propio `configuracion/config.json` con los datos de conexión a BD y los endpoints. Ejemplo (`modulos/solicitudes/configuracion/config.json`):

```json
{
  "db_engine": "postgres",
  "host": "localhost",
  "port": 5432,
  "user": "postgres",
  "password": "TU_PASSWORD",
  "database": "solicitudes_db",
  "api_base": "http://localhost:8000"
}
```

Cambia `db_engine` a `"mysql"` o `"postgres"` según el motor que quieras usar, y ajusta las credenciales.

> ⚠️ **Seguridad:** los `config.json` actuales tienen credenciales reales en texto plano. Antes de compartir o desplegar este repo, sácalos del control de versiones (agrégalos a `.gitignore`) y usa variables de entorno o un `.env` no versionado.

Los scripts para crear las tablas están en `modulos/<modulo>/configuracion/ScriptMysql.sql` y `ScriptPostgress.sql`.

## Ejecución

Cada módulo se levanta por separado, por ejemplo:

```bash
# Módulo de solicitudes
uvicorn gateway.main_solicitud:app --reload --port 8000

# Módulo de productos
uvicorn gateway.main_producto:app --reload --port 8001

# Módulo de comentarios
uvicorn gateway.main:app --reload --port 8002
```

(Ajusta los puertos según cómo quieras correrlos en paralelo.)

## Endpoints (ejemplo: Solicitudes)

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/solicitud/` | Crear una solicitud |
| GET | `/solicitud/` | Listar todas las solicitudes |
| GET | `/solicitud/{id}` | Obtener una solicitud por id |
| PUT | `/solicitud/{id}` | Actualizar una solicitud |
| DELETE | `/solicitud/{id}` | Eliminar una solicitud |

Los módulos de Productos y Comentarios siguen el mismo patrón CRUD bajo sus respectivos prefijos.

## Documentación adicional

- `Guia_Proyecto.docx` / `Guia_Proyecto.pdf` — guía/enunciado original del proyecto.
- `Modelado.eap` — modelo UML (Enterprise Architect).
- `*_rest_client.http` — colecciones de pruebas de la API (compatibles con la extensión REST Client de VS Code).

## Estado del proyecto

Proyecto académico enfocado en practicar arquitectura por capas y patrones de diseño (Factory Method, Observer) sobre un backend con FastAPI. Pendiente de mejoras como manejo centralizado de errores, validaciones de entrada, autenticación y manejo seguro de credenciales.
