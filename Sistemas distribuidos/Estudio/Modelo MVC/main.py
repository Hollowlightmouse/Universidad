from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db, engine
import models   import tipoId
import schemas import tipoIdCreate, personasCreate, generosCreate
import schemas import tipoIdResponse, personasResponse, generosResponse
import models


models.Base.metadata.create_all(bind=engine)

app= FastAPI(title="API tipos ID", version="1.0")

@app.post("/tipoId/", response_model=tipoIdResponse, status_code=status.HTTP_201_CREATED)
def crear_tipoId(tipoId: tipoIdCreate, db: Session = Depends(get_db)):
    db_tipoId = db.query(models.tipoId).filter(models.tipoId.i_tipoId == tipoId.i_tipoId).first()
    if db_tipoId:
        raise HTTPException(status_code=400, detail="Tipo ID ya existe")
    db_tipoID= tipoId(**tipoId.dict())
    db.add(db_tipoID)
    db.commit()
    db.refresh(db_tipoID)
    return db_tipoID