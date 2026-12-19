# Main es para las rutas y los endpoints

from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
import models, schemas, database

# Creamos las tablas en la base de datos
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# Endpoint raíz 
@app.get("/")
def raiz():
    return RedirectResponse(url="/docs")

# Agregamos las dependencias para obtener la base de datos
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/tareas/", response_model=schemas.TareaResponse)
def crear_tarea(tarea: schemas.TareaCreate, db: Session = Depends(get_db)):
    db_tarea = models.Tarea(**tarea.dict())
    db.add(db_tarea)
    db.commit()
    db.refresh(db_tarea)
    return db_tarea

@app.get("/tareas/", response_model=list[schemas.TareaResponse])
def leer_tareas(db: Session = Depends(get_db)):
    return db.query(models.Tarea).all()

@app.put("/tareas/{tarea_id}", response_model=schemas.TareaResponse)
def actualizar_tarea(tarea_id: int, tarea: schemas.TareaCreate, db: Session = Depends(get_db)):
    # Buscamos la tarea en la BD
    db_tarea = db.query(models.Tarea).filter(models.Tarea.id == tarea_id).first()
    
    # Si no existe, lanzamos un error 404
    if db_tarea is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    
    # Actualizamos los campos
    db_tarea.titulo = tarea.titulo
    db_tarea.completada = tarea.completada
    db.commit()
    db.refresh(db_tarea)
    return db_tarea

@app.delete("/tareas/{tarea_id}")
def borrar_tarea(tarea_id: int, db: Session = Depends(get_db)):
    db_tarea = db.query(models.Tarea).filter(models.Tarea.id == tarea_id).first()
    
    if db_tarea is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    
    db.delete(db_tarea)
    db.commit()
    return {"mensaje": f"Tarea con ID {tarea_id} eliminada correctamente"}