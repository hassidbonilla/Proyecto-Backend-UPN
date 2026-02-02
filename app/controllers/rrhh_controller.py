from sqlalchemy.orm import Session
from fastapi import HTTPException

from app import schemas, crud, models


# Empleados RRHH

def create_empleado(db: Session, body: schemas.EmpleadoRRHHCreate):
    usuario = crud.get_usuario(db, body.agente_id)
    if not usuario:
        raise HTTPException(status_code=400, detail="Usuario (agente) no existe")
    return crud.create_empleado_rrhh(db, body)


def list_empleados(db: Session):
    return crud.list_empleados_rrhh(db)


def get_empleado(db: Session, empleado_id: int):
    empleado = crud.get_empleado_rrhh(db, empleado_id)
    if not empleado:
        raise HTTPException(status_code=404, detail="Empleado RRHH no encontrado")
    return empleado


# Asistencia

def create_asistencia(db: Session, body: schemas.AsistenciaCreate):
    usuario = crud.get_usuario(db, body.agente_id)
    if not usuario:
        raise HTTPException(status_code=400, detail="Usuario (agente) no existe")
    return crud.create_asistencia(db, body)


def list_asistencias(db: Session):
    return crud.list_asistencias(db)


def get_asistencia(db: Session, asistencia_id: int):
    asistencia = crud.get_asistencia(db, asistencia_id)
    if not asistencia:
        raise HTTPException(status_code=404, detail="Registro de asistencia no encontrado")
    return asistencia


# Ausencias

def create_ausencia(db: Session, body: schemas.AusenciaCreate):
    usuario = crud.get_usuario(db, body.agente_id)
    if not usuario:
        raise HTTPException(status_code=400, detail="Usuario (agente) no existe")
    return crud.create_ausencia(db, body)


def list_ausencias(db: Session):
    return crud.list_ausencias(db)


def get_ausencia(db: Session, ausencia_id: int):
    ausencia = crud.get_ausencia(db, ausencia_id)
    if not ausencia:
        raise HTTPException(status_code=404, detail="Ausencia no encontrada")
    return ausencia


# Planilla

def create_planilla(db: Session, body: schemas.PlanillaCreate):
    usuario = crud.get_usuario(db, body.agente_id)
    if not usuario:
        raise HTTPException(status_code=400, detail="Usuario (agente) no existe")
    return crud.create_planilla(db, body)


def list_planillas(db: Session):
    return crud.list_planillas(db)


def get_planilla(db: Session, planilla_id: int):
    planilla = crud.get_planilla(db, planilla_id)
    if not planilla:
        raise HTTPException(status_code=404, detail="Planilla no encontrada")
    return planilla


# Descuentos RRHH

def create_descuento(db: Session, body: schemas.DescuentoRRHHCreate):
    planilla = crud.get_planilla(db, body.planilla_id)
    if not planilla:
        raise HTTPException(status_code=400, detail="Planilla no existe")
    return crud.create_descuento_rrhh(db, body)


def list_descuentos(db: Session):
    return crud.list_descuentos_rrhh(db)


def get_descuento(db: Session, descuento_id: int):
    descuento = crud.get_descuento_rrhh(db, descuento_id)
    if not descuento:
        raise HTTPException(status_code=404, detail="Descuento no encontrado")
    return descuento
