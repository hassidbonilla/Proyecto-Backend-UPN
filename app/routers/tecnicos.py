from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app import schemas
from app.controllers import tecnicos_controller

router = APIRouter(
    prefix="/tecnicos",
    tags=["tecnicos"],
)


@router.post("", response_model=schemas.TecnicoOut, status_code=201)
def create_tecnico(body: schemas.TecnicoCreate, db: Session = Depends(get_db)):
    return tecnicos_controller.create_tecnico(db, body)


@router.get("", response_model=list[schemas.TecnicoOut])
def list_tecnicos(db: Session = Depends(get_db)):
    return tecnicos_controller.list_tecnicos(db)
