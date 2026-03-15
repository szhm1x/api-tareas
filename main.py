from pydantic import BaseModel
from fastapi import FastAPI, HTTPException

class Tarea(BaseModel):
    id: int = 0
    titulo: str
    descripcion: str
    completada: bool = False
    
app = FastAPI()

tareas = []

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a la API de Tareas"}

@app.post("/tareas")
def crear_tarea(tarea: Tarea):
    tarea.id = len(tareas) + 1
    tareas.append(tarea)
    return {"mensaje": "Tarea creada", "tarea": tarea}

@app.get("/tareas")
def mostrar_tareas():
    return tareas

@app.put("/tareas/{id}")
def actualizar_tarea(id:int, tarea: Tarea):
    for t in tareas:
        if t.id == id:
            t.titulo = tarea.titulo
            t.descripcion = tarea.descripcion
            t.completada = tarea.completada
            t.id = id
            
            return {"mensaje": "Tarea Actualizada", "Tarea": t}
    raise HTTPException(status_code=404, detail="Tarea no encontrada")

@app.delete("/tareas/{id}")
def eliminar_tarea(id:int):
    for t in tareas:
        if t.id == id:
            tareas.remove(t)
            return {"mensaje": "Tarea eliminada"}
    raise HTTPException(status_code=404, detail="Tarea no encontrada")