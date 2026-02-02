from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app import schemas
from app.controllers import usuarios_controller

router = APIRouter(
    prefix="/usuarios",
    tags=["usuarios"],
)


@router.post("", response_model=schemas.UsuarioOut, status_code=201)
def create_usuario(body: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    return usuarios_controller.create_usuario(db, body)


@router.get("", response_model=list[schemas.UsuarioOut])
def list_usuarios(db: Session = Depends(get_db)):
    return usuarios_controller.list_usuarios(db)
