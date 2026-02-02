from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app import schemas
from app.controllers import contabilidad_controller

router = APIRouter(
    prefix="/contabilidad",
    tags=["contabilidad"],
)


# Cuentas contables

@router.post("/cuentas", response_model=schemas.CuentaContableOut, status_code=201)
def create_cuenta(body: schemas.CuentaContableCreate, db: Session = Depends(get_db)):
    return contabilidad_controller.create_cuenta(db, body)


@router.get("/cuentas", response_model=list[schemas.CuentaContableOut])
def list_cuentas(db: Session = Depends(get_db)):
    return contabilidad_controller.list_cuentas(db)


@router.get("/cuentas/{cuenta_id}", response_model=schemas.CuentaContableOut)
def get_cuenta(cuenta_id: int, db: Session = Depends(get_db)):
    return contabilidad_controller.get_cuenta(db, cuenta_id)


# Asientos contables

@router.post("/asientos", response_model=schemas.AsientoContableOut, status_code=201)
def create_asiento(body: schemas.AsientoContableCreate, db: Session = Depends(get_db)):
    return contabilidad_controller.create_asiento(db, body)


@router.get("/asientos", response_model=list[schemas.AsientoContableOut])
def list_asientos(db: Session = Depends(get_db)):
    return contabilidad_controller.list_asientos(db)


@router.get("/asientos/{asiento_id}", response_model=schemas.AsientoContableOut)
def get_asiento(asiento_id: int, db: Session = Depends(get_db)):
    return contabilidad_controller.get_asiento(db, asiento_id)


# Movimientos contables

@router.post("/movimientos", response_model=schemas.MovimientoContableOut, status_code=201)
def create_movimiento(body: schemas.MovimientoContableCreate, db: Session = Depends(get_db)):
    return contabilidad_controller.create_movimiento(db, body)


@router.get("/movimientos", response_model=list[schemas.MovimientoContableOut])
def list_movimientos(db: Session = Depends(get_db)):
    return contabilidad_controller.list_movimientos(db)


@router.get("/movimientos/{movimiento_id}", response_model=schemas.MovimientoContableOut)
def get_movimiento(movimiento_id: int, db: Session = Depends(get_db)):
    return contabilidad_controller.get_movimiento(db, movimiento_id)
