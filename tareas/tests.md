Tests de API – Postman Screenshots

Servidor usado: `http://127.0.0.1:8000`



1.GET /api/v1/tareas/  → 200 OK (listar)
Descripción: Solicita la lista de tareas registradas en la API. La respuesta muestra `count`, paginación y los objetos JSON con sus campos (`id`, `titulo`, `hecho`,`created_at`).

Captura:

![alt text](image.png)


2.POST /api/v1/tareas/  → 201 Created (crear)
Descripción: Envia una nueva tarea en formato JSON. La API responde con 201 Created y devuelve el objeto creado con su `id` asignado automáticamente.

Captura:

![alt text](image-1.png)


3.GET /api/v1/tareas/3/  → 200 OK (detalle)
Descripción: Consulta una tarea específica a través de su `id`. La API devuelve el objeto completo con sus atributos actuales (`id`, `titulo`, `hecho`, `created_at`).

Captura:

![alt text](image-2.png)


4.PATCH /api/v1/tareas/3/  → 200 OK (actualizar hecho=true)
Descripción: Actualiza parcialmente la tarea marcada por ID. En este caso se modifica el campo `hecho` a `true`.

Captura:

![alt text](image-3.png)

5.GET /api/v1/tareas/9999/  → 404 Not Found (error esperado)
Descripción: Se consulta un recurso que no existe en la base de datos. La API responde correctamente con 404 Not Found, indicando que el ID solicitado no tiene coincidencias.

Captura:

![alt text](image-4.png)

++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

Verificación desde navegador (Django REST Framework UI)

Descripción: También se accedió al endpoint desde el navegador y la API respondió correctamente en formato JSON utilizando la interfaz moderna de Django REST Framework.

Captura:

![alt text](image-5.png)
