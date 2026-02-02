from sqlalchemy.orm import Session
from sqlalchemy import select
from . import models, schemas


# ==========================
# CRUD CONTABILIDAD
# ==========================

# Cuentas contables

def create_cuenta_contable(db: Session, data: schemas.CuentaContableCreate) -> models.CuentaContable:
    cuenta = models.CuentaContable(**data.model_dump())
    db.add(cuenta)
    db.commit()
    db.refresh(cuenta)
    return cuenta


def list_cuentas_contables(db: Session) -> list[models.CuentaContable]:
    stmt = select(models.CuentaContable)
    return list(db.execute(stmt).scalars())


def get_cuenta_contable(db: Session, cuenta_id: int) -> models.CuentaContable | None:
    return db.get(models.CuentaContable, cuenta_id)


# Asientos contables

def create_asiento_contable(db: Session, data: schemas.AsientoContableCreate) -> models.AsientoContable:
    asiento = models.AsientoContable(**data.model_dump(exclude_unset=True))
    db.add(asiento)
    db.commit()
    db.refresh(asiento)
    return asiento


def list_asientos_contables(db: Session) -> list[models.AsientoContable]:
    stmt = select(models.AsientoContable)
    return list(db.execute(stmt).scalars())


def get_asiento_contable(db: Session, asiento_id: int) -> models.AsientoContable | None:
    return db.get(models.AsientoContable, asiento_id)


# Movimientos contables

def create_movimiento_contable(db: Session, data: schemas.MovimientoContableCreate) -> models.MovimientoContable:
    movimiento = models.MovimientoContable(**data.model_dump())
    db.add(movimiento)
    db.commit()
    db.refresh(movimiento)
    return movimiento


def list_movimientos_contables(db: Session) -> list[models.MovimientoContable]:
    stmt = select(models.MovimientoContable)
    return list(db.execute(stmt).scalars())


def get_movimiento_contable(db: Session, movimiento_id: int) -> models.MovimientoContable | None:
    return db.get(models.MovimientoContable, movimiento_id)


# ==========================
# CRUD RRHH
# ==========================

# Empleados RRHH

def create_empleado_rrhh(db: Session, data: schemas.EmpleadoRRHHCreate) -> models.EmpleadoRRHH:
    empleado = models.EmpleadoRRHH(**data.model_dump())
    db.add(empleado)
    db.commit()
    db.refresh(empleado)
    return empleado


def list_empleados_rrhh(db: Session) -> list[models.EmpleadoRRHH]:
    stmt = select(models.EmpleadoRRHH)
    return list(db.execute(stmt).scalars())


def get_empleado_rrhh(db: Session, empleado_id: int) -> models.EmpleadoRRHH | None:
    return db.get(models.EmpleadoRRHH, empleado_id)


# Asistencia

def create_asistencia(db: Session, data: schemas.AsistenciaCreate) -> models.Asistencia:
    registro = models.Asistencia(**data.model_dump())
    db.add(registro)
    db.commit()
    db.refresh(registro)
    return registro


def list_asistencias(db: Session) -> list[models.Asistencia]:
    stmt = select(models.Asistencia)
    return list(db.execute(stmt).scalars())


def get_asistencia(db: Session, asistencia_id: int) -> models.Asistencia | None:
    return db.get(models.Asistencia, asistencia_id)


# Ausencias

def create_ausencia(db: Session, data: schemas.AusenciaCreate) -> models.Ausencia:
    ausencia = models.Ausencia(**data.model_dump())
    db.add(ausencia)
    db.commit()
    db.refresh(ausencia)
    return ausencia


def list_ausencias(db: Session) -> list[models.Ausencia]:
    stmt = select(models.Ausencia)
    return list(db.execute(stmt).scalars())


def get_ausencia(db: Session, ausencia_id: int) -> models.Ausencia | None:
    return db.get(models.Ausencia, ausencia_id)


# Planilla

def create_planilla(db: Session, data: schemas.PlanillaCreate) -> models.Planilla:
    planilla = models.Planilla(**data.model_dump())
    db.add(planilla)
    db.commit()
    db.refresh(planilla)
    return planilla


def list_planillas(db: Session) -> list[models.Planilla]:
    stmt = select(models.Planilla)
    return list(db.execute(stmt).scalars())


def get_planilla(db: Session, planilla_id: int) -> models.Planilla | None:
    return db.get(models.Planilla, planilla_id)


# Descuentos RRHH

def create_descuento_rrhh(db: Session, data: schemas.DescuentoRRHHCreate) -> models.DescuentoRRHH:
    descuento = models.DescuentoRRHH(**data.model_dump())
    db.add(descuento)
    db.commit()
    db.refresh(descuento)
    return descuento


def list_descuentos_rrhh(db: Session) -> list[models.DescuentoRRHH]:
    stmt = select(models.DescuentoRRHH)
    return list(db.execute(stmt).scalars())


def get_descuento_rrhh(db: Session, descuento_id: int) -> models.DescuentoRRHH | None:
    return db.get(models.DescuentoRRHH, descuento_id)


# ==========================
# CRUD TICKETING (EXISTENTE)
# ==========================

# ==== USUARIOS ====

def create_usuario(db: Session, data: schemas.UsuarioCreate) -> models.Usuario:
    usuario = models.Usuario(**data.model_dump())
    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    return usuario


def list_usuarios(db: Session) -> list[models.Usuario]:
    stmt = select(models.Usuario)
    return list(db.execute(stmt).scalars())


def get_usuario(db: Session, usuario_id: int) -> models.Usuario | None:
    return db.get(models.Usuario, usuario_id)


def create_cliente(db: Session, usuario_id: int) -> models.Cliente:
    cliente = models.Cliente(usuario_id=usuario_id)
    db.add(cliente)
    db.commit()
    db.refresh(cliente)
    return cliente


def list_clientes(db: Session) -> list[models.Cliente]:
    stmt = select(models.Cliente)
    return list(db.execute(stmt).scalars())


# ==== TECNICOS ====

def create_tecnico(db: Session, usuario_id: int) -> models.Tecnico:
    tecnico = models.Tecnico(usuario_id=usuario_id)
    db.add(tecnico)
    db.commit()
    db.refresh(tecnico)
    return tecnico


def list_tecnicos(db: Session) -> list[models.Tecnico]:
    stmt = select(models.Tecnico)
    return list(db.execute(stmt).scalars())


def get_tecnico(db: Session, tecnico_id: int) -> models.Tecnico | None:
    return db.get(models.Tecnico, tecnico_id)


# ==== TICKETS ====

def create_ticket(db: Session, data: schemas.TicketCreate) -> models.Ticket:
    ticket = models.Ticket(**data.model_dump())
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket


def list_tickets(db: Session, skip: int = 0, limit: int = 100) -> list[models.Ticket]:
    stmt = select(models.Ticket).offset(skip).limit(limit)
    return list(db.execute(stmt).scalars())


def get_ticket(db: Session, ticket_id: int) -> models.Ticket | None:
    return db.get(models.Ticket, ticket_id)


def update_ticket(db: Session, ticket: models.Ticket, data: schemas.TicketUpdate) -> models.Ticket:
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(ticket, k, v)
    db.commit()
    db.refresh(ticket)
    return ticket


def delete_ticket(db: Session, ticket: models.Ticket) -> None:
    db.delete(ticket)
    db.commit()
