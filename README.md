# API de Tareas 📝

API REST construida con FastAPI para gestionar una lista de tareas (To-Do List).

## Tecnologías
- Python 3.14+
- FastAPI
- Pydantic
- Uvicorn

## Instalación
```bash
pip install fastapi uvicorn
```

## Uso
```bash
uvicorn main:app --reload
```
Abre http://127.0.0.1:8000/docs para probar la API en Swagger UI.

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | / | Bienvenida |
| GET | /tareas | Obtener todas las tareas |
| POST | /tareas | Crear una tarea |
| PUT | /tareas/{id} | Actualizar una tarea |
| DELETE | /tareas/{id} | Eliminar una tarea |

## Manejo de errores
- `404` → Tarea no encontrada