from sqlalchemy.orm import Session
from fastapi import HTTPException

from app import schemas, crud


def create_tecnico(db: Session, body: schemas.TecnicoCreate):
    usuario = crud.get_usuario(db, body.usuario_id)
    if not usuario:
        raise HTTPException(status_code=400, detail="Usuario no existe")
    return crud.create_tecnico(db, body.usuario_id)


def list_tecnicos(db: Session):
    return crud.list_tecnicos(db)
