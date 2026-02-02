from sqlalchemy.orm import Session

from app import schemas, crud


def create_usuario(db: Session, body: schemas.UsuarioCreate):
    return crud.create_usuario(db, body)


def list_usuarios(db: Session):
    return crud.list_usuarios(db)
