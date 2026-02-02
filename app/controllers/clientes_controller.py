from sqlalchemy.orm import Session
from fastapi import HTTPException

from app import schemas, crud


def create_cliente(db: Session, body: schemas.ClienteCreate):
    usuario = crud.get_usuario(db, body.usuario_id)
    if not usuario:
        raise HTTPException(status_code=400, detail="Usuario no existe")
    return crud.create_cliente(db, body.usuario_id)


def list_clientes(db: Session):
    return crud.list_clientes(db)
