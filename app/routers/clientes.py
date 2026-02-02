from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app import schemas
from app.controllers import clientes_controller

router = APIRouter(
    prefix="/clientes",
    tags=["clientes"],
)


@router.post("", response_model=schemas.ClienteOut, status_code=201)
def create_cliente(body: schemas.ClienteCreate, db: Session = Depends(get_db)):
    return clientes_controller.create_cliente(db, body)


@router.get("", response_model=list[schemas.ClienteOut])
def list_clientes(db: Session = Depends(get_db)):
    return clientes_controller.list_clientes(db)
