API de Tareas – Django + DRF

Objetivo
API REST mínima para gestionar Tareas con Django y Django REST Framework.

Recursos y URIs
Lista / Crear: `GET/POST /api/v1/tareas/`
Detalle / Actualizar / Eliminar**: `GET/PATCH/DELETE /api/v1/tareas/{id}/`

Modelo `Tarea`
```json
{
  "id": 1,
  "titulo": "primera tarea",
  "hecho": false,
  "created_at": "2025-10-15T15:12:00Z"
}
```

Verbos y códigos HTTP
 `GET /api/v1/tareas/` → 200 OK. Lista paginada.
 `POST /api/v1/tareas/` → 201 Created. Crea una tarea.
  400 Bad Request si faltan/son inválidos los datos.
 `GET /api/v1/tareas/{id}/` → 200 OK. Detalle.
  404 Not Found si no existe.
`PATCH /api/v1/tareas/{id}/` → 200 OK. Actualiza `titulo` o `hecho`.
400 Bad Request datos inválidos / tipos incorrectos.
404 Not Found si no existe.
 `DELETE /api/v1/tareas/{id}/` → 204 No Content.

Reglas REST
Stateless: cada petición se procesa sin usar sesión; el servidor no mantiene estado del cliente.
JSON: se usa `Content-Type: application/json` en request/response.
Versionado: la versión va en la ruta (`/api/v1/...`) para poder publicar `/api/v2/...` sin romper clientes.
Idempotencia:
 `GET` no cambia estado si se repite.
 `PATCH` con el mismo cuerpo repetido deja el recurso en el mismo estado.

Arquitectura por capas
```
[ Cliente (curl/SPA) ]                  -> Consume la API mediante HTTP.
            |
         HTTP/JSON
            |
[ API /api/v1 (DRF ViewSets/URLs) ]     -> Define rutas, mapea verbos a acciones CRUD.
            |
[ Lógica/Serializers (validación) ]     -> Valida datos y (de)serializa JSON <-> Python.
            |
[ Modelo Django (ORM) ]                 -> Modelo Tarea y operaciones a BD.
            |
[ DB SQLite (local) ]                   -> Persistencia.
```

Paso a paso
```bash
pip install django djangorestframework
python manage.py migrate
python manage.py runserver
# Abrir: http://127.0.0.1:8000/api/v1/tareas/
```

Config DRF usada (en `settings.py`)
```python
REST_FRAMEWORK = {
  "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
  "PAGE_SIZE": 10
}
```
