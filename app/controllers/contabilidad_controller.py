from sqlalchemy.orm import Session
from fastapi import HTTPException

from app import schemas, crud, models


# Cuentas contables

def create_cuenta(db: Session, body: schemas.CuentaContableCreate):
    # Validar que no exista código duplicado
    cuentas = crud.list_cuentas_contables(db)
    if any(c.codigo == body.codigo for c in cuentas):
        raise HTTPException(status_code=400, detail="Código de cuenta ya existe")
    return crud.create_cuenta_contable(db, body)


def list_cuentas(db: Session):
    return crud.list_cuentas_contables(db)


def get_cuenta(db: Session, cuenta_id: int):
    cuenta = crud.get_cuenta_contable(db, cuenta_id)
    if not cuenta:
        raise HTTPException(status_code=404, detail="Cuenta contable no encontrada")
    return cuenta


# Asientos contables

def create_asiento(db: Session, body: schemas.AsientoContableCreate):
    return crud.create_asiento_contable(db, body)


def list_asientos(db: Session):
    return crud.list_asientos_contables(db)


def get_asiento(db: Session, asiento_id: int):
    asiento = crud.get_asiento_contable(db, asiento_id)
    if not asiento:
        raise HTTPException(status_code=404, detail="Asiento contable no encontrado")
    return asiento


# Movimientos contables

def create_movimiento(db: Session, body: schemas.MovimientoContableCreate):
    # Validar existencia de asiento y cuenta
    asiento = crud.get_asiento_contable(db, body.asiento_id)
    if not asiento:
        raise HTTPException(status_code=400, detail="Asiento contable no existe")

    cuenta = crud.get_cuenta_contable(db, body.cuenta_id)
    if not cuenta:
        raise HTTPException(status_code=400, detail="Cuenta contable no existe")

    # Validar que no sea simultáneamente 0 en debe y haber
    if body.debe == 0 and body.haber == 0:
        raise HTTPException(status_code=400, detail="Debe o haber debe ser distinto de 0")

    return crud.create_movimiento_contable(db, body)


def list_movimientos(db: Session):
    return crud.list_movimientos_contables(db)


def get_movimiento(db: Session, movimiento_id: int):
    mov = crud.get_movimiento_contable(db, movimiento_id)
    if not mov:
        raise HTTPException(status_code=404, detail="Movimiento contable no encontrado")
    return mov
