from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app import schemas
from app.controllers import rrhh_controller

router = APIRouter(
    prefix="/rrhh",
    tags=["rrhh"],
)


# Empleados RRHH

@router.post("/empleados", response_model=schemas.EmpleadoRRHHOut, status_code=201)
def create_empleado(body: schemas.EmpleadoRRHHCreate, db: Session = Depends(get_db)):
    return rrhh_controller.create_empleado(db, body)


@router.get("/empleados", response_model=list[schemas.EmpleadoRRHHOut])
def list_empleados(db: Session = Depends(get_db)):
    return rrhh_controller.list_empleados(db)


@router.get("/empleados/{empleado_id}", response_model=schemas.EmpleadoRRHHOut)
def get_empleado(empleado_id: int, db: Session = Depends(get_db)):
    return rrhh_controller.get_empleado(db, empleado_id)


# Asistencia

@router.post("/asistencia", response_model=schemas.AsistenciaOut, status_code=201)
def create_asistencia(body: schemas.AsistenciaCreate, db: Session = Depends(get_db)):
    return rrhh_controller.create_asistencia(db, body)


@router.get("/asistencia", response_model=list[schemas.AsistenciaOut])
def list_asistencias(db: Session = Depends(get_db)):
    return rrhh_controller.list_asistencias(db)


@router.get("/asistencia/{asistencia_id}", response_model=schemas.AsistenciaOut)
def get_asistencia(asistencia_id: int, db: Session = Depends(get_db)):
    return rrhh_controller.get_asistencia(db, asistencia_id)


# Ausencias

@router.post("/ausencias", response_model=schemas.AusenciaOut, status_code=201)
def create_ausencia(body: schemas.AusenciaCreate, db: Session = Depends(get_db)):
    return rrhh_controller.create_ausencia(db, body)


@router.get("/ausencias", response_model=list[schemas.AusenciaOut])
def list_ausencias(db: Session = Depends(get_db)):
    return rrhh_controller.list_ausencias(db)


@router.get("/ausencias/{ausencia_id}", response_model=schemas.AusenciaOut)
def get_ausencia(ausencia_id: int, db: Session = Depends(get_db)):
    return rrhh_controller.get_ausencia(db, ausencia_id)


# Planilla

@router.post("/planillas", response_model=schemas.PlanillaOut, status_code=201)
def create_planilla(body: schemas.PlanillaCreate, db: Session = Depends(get_db)):
    return rrhh_controller.create_planilla(db, body)


@router.get("/planillas", response_model=list[schemas.PlanillaOut])
def list_planillas(db: Session = Depends(get_db)):
    return rrhh_controller.list_planillas(db)


@router.get("/planillas/{planilla_id}", response_model=schemas.PlanillaOut)
def get_planilla(planilla_id: int, db: Session = Depends(get_db)):
    return rrhh_controller.get_planilla(db, planilla_id)


# Descuentos RRHH

@router.post("/descuentos", response_model=schemas.DescuentoRRHHOut, status_code=201)
def create_descuento(body: schemas.DescuentoRRHHCreate, db: Session = Depends(get_db)):
    return rrhh_controller.create_descuento(db, body)


@router.get("/descuentos", response_model=list[schemas.DescuentoRRHHOut])
def list_descuentos(db: Session = Depends(get_db)):
    return rrhh_controller.list_descuentos(db)


@router.get("/descuentos/{descuento_id}", response_model=schemas.DescuentoRRHHOut)
def get_descuento(descuento_id: int, db: Session = Depends(get_db)):
    return rrhh_controller.get_descuento(db, descuento_id)
