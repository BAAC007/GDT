# API REST de Gestión de Tareas (GDT)

API RESTful desarrollada en Python utilizando **FastAPI**. Este proyecto permite gestionar tareas de forma eficiente mediante operaciones CRUD, conectando con una base de datos SQLite a través de un ORM.

## Tecnologías utilizadas
- **Python 3.12**
- **FastAPI**: Framework web moderno y de alto rendimiento.
- **Uvicorn**: Servidor ASGI para ejecutar la aplicación.
- **SQLAlchemy**: ORM para la interacción con la base de datos.
- **Pydantic**: Validación de datos y esquemas.
- **SQLite**: Base de datos relacional embebida.

## Estructura del proyecto
```text
GDT/
│── main.py         # Rutas, endpoints y lógica principal
│── database.py     # Configuración del motor y sesión de SQLite
│── models.py       # Modelos de la base de datos (ORM)
│── schemas.py      # Validación de datos de entrada/salida (Pydantic)
│── tareas.db       # Archivo de base de datos (se genera automáticamente)
│── venv/           # Entorno virtual
│── requirements.txt# Dependencias del proyecto