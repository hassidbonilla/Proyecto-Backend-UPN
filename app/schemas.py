from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# ==========================
# ESQUEMAS CONTABILIDAD
# ==========================

class CuentaContableBase(BaseModel):
    codigo: str = Field(..., max_length=20)
    nombre: str = Field(..., max_length=200)
    tipo: str = Field(..., max_length=20)


class CuentaContableCreate(CuentaContableBase):
    pass


class CuentaContableOut(CuentaContableBase):
    id: int

    model_config = {"from_attributes": True}


class AsientoContableBase(BaseModel):
    fecha: datetime | None = None
    descripcion: Optional[str] = None


class AsientoContableCreate(AsientoContableBase):
    pass


class AsientoContableOut(AsientoContableBase):
    id: int

    model_config = {"from_attributes": True}


class MovimientoContableBase(BaseModel):
    asiento_id: int
    cuenta_id: int
    debe: float = 0
    haber: float = 0


class MovimientoContableCreate(MovimientoContableBase):
    pass


class MovimientoContableOut(MovimientoContableBase):
    id: int

    model_config = {"from_attributes": True}


# ==========================
# ESQUEMAS RRHH
# ==========================

class EmpleadoRRHHBase(BaseModel):
    agente_id: int
    tipo_contrato: str
    fecha_inicio: datetime
    fecha_fin: Optional[datetime] = None
    salario_mensual: float
    forma_pago: str = "mensual"
    banco: Optional[str] = None
    cuenta_bancaria: Optional[str] = None
    estado_laboral: str = "activo"


class EmpleadoRRHHCreate(EmpleadoRRHHBase):
    pass


class EmpleadoRRHHOut(EmpleadoRRHHBase):
    id: int

    model_config = {"from_attributes": True}


class AsistenciaBase(BaseModel):
    agente_id: int
    fecha: datetime
    hora_entrada: Optional[datetime] = None
    hora_salida: Optional[datetime] = None
    horas_trabajadas: Optional[float] = None
    horas_extra: float = 0
    estado: str = "asistio"


class AsistenciaCreate(AsistenciaBase):
    pass


class AsistenciaOut(AsistenciaBase):
    id: int

    model_config = {"from_attributes": True}


class AusenciaBase(BaseModel):
    agente_id: int
    fecha_inicio: datetime
    fecha_fin: datetime
    tipo_ausencia: str
    con_goce: bool = True


class AusenciaCreate(AusenciaBase):
    pass


class AusenciaOut(AusenciaBase):
    id: int

    model_config = {"from_attributes": True}


class PlanillaBase(BaseModel):
    periodo: str
    agente_id: int
    salario_base: float
    horas_extra: float = 0
    monto_horas_extra: float = 0
    comisiones: float = 0
    descuentos: float = 0
    salario_neto: float
    fecha_pago: Optional[datetime] = None
    estado: str = "pendiente"


class PlanillaCreate(PlanillaBase):
    pass


class PlanillaOut(PlanillaBase):
    id: int

    model_config = {"from_attributes": True}


class DescuentoRRHHBase(BaseModel):
    planilla_id: int
    tipo_descuento: str
    monto: float


class DescuentoRRHHCreate(DescuentoRRHHBase):
    pass


class DescuentoRRHHOut(DescuentoRRHHBase):
    id: int

    model_config = {"from_attributes": True}


# ==========================
# ESQUEMAS TICKETING (EXISTENTES)
# ==========================

class UsuarioBase(BaseModel):
    nombre: str = Field(..., max_length=100)
    email: str = Field(..., max_length=120)
    # Roles internos del call center (ej: admin, tecnico, rrhh, agente)
    rol: str = Field(..., max_length=20)


class UsuarioCreate(UsuarioBase):
    pass


class UsuarioOut(UsuarioBase):
    id: int

    model_config = {"from_attributes": True}


class ClienteCreate(BaseModel):
    usuario_id: int


class ClienteOut(BaseModel):
    id: int
    usuario: UsuarioOut

    model_config = {"from_attributes": True}


class TecnicoCreate(BaseModel):
    usuario_id: int


class TecnicoOut(BaseModel):
    id: int
    usuario: UsuarioOut

    model_config = {"from_attributes": True}


class TicketBase(BaseModel):
    titulo: str = Field(..., max_length=200)
    descripcion: Optional[str] = None
    estado: str = Field(default="abierto")
    prioridad: str = Field(default="media")


class TicketCreate(TicketBase):
    usuario_id: int
    tecnico_id: Optional[int] = None


class TicketUpdate(BaseModel):
    titulo: Optional[str] = Field(None, max_length=200)
    descripcion: Optional[str] = None
    estado: Optional[str] = None
    prioridad: Optional[str] = None
    tecnico_id: Optional[int] = None


class TicketOut(TicketBase):
    id: int
    usuario_id: int
    tecnico_id: Optional[int]
    creado_en: datetime
    actualizado_en: datetime

    model_config = {"from_attributes": True}
