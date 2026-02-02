from datetime import datetime, date, time
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, Text, ForeignKey, DateTime, Numeric, Date, Time, Boolean
from .database import Base


# ==========================
# MÓDULO DE CONTABILIDAD
# ==========================

class CuentaContable(Base):
    __tablename__ = "cuentas_contables"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    codigo: Mapped[str] = mapped_column(String(20), unique=True, index=True, nullable=False)
    nombre: Mapped[str] = mapped_column(String(200), nullable=False)
    tipo: Mapped[str] = mapped_column(String(20), nullable=False)  # activo, pasivo, capital, ingreso, gasto

    movimientos: Mapped[list["MovimientoContable"]] = relationship(back_populates="cuenta")


class AsientoContable(Base):
    __tablename__ = "asientos_contables"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    fecha: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    descripcion: Mapped[str | None] = mapped_column(Text, nullable=True)

    movimientos: Mapped[list["MovimientoContable"]] = relationship(back_populates="asiento")


class MovimientoContable(Base):
    __tablename__ = "movimientos_contables"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    asiento_id: Mapped[int] = mapped_column(ForeignKey("asientos_contables.id"), nullable=False)
    cuenta_id: Mapped[int] = mapped_column(ForeignKey("cuentas_contables.id"), nullable=False)

    debe: Mapped[float] = mapped_column(Numeric(12, 2), default=0)
    haber: Mapped[float] = mapped_column(Numeric(12, 2), default=0)

    asiento: Mapped[AsientoContable] = relationship(back_populates="movimientos")
    cuenta: Mapped[CuentaContable] = relationship(back_populates="movimientos")


# ==========================
# MÓDULO DE RECURSOS HUMANOS
# ==========================

class EmpleadoRRHH(Base):
    __tablename__ = "empleados_rrhh"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    agente_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    tipo_contrato: Mapped[str] = mapped_column(String(50), nullable=False)
    fecha_inicio: Mapped[date] = mapped_column(Date, nullable=False)
    fecha_fin: Mapped[date | None] = mapped_column(Date, nullable=True)
    salario_mensual: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    forma_pago: Mapped[str] = mapped_column(String(20), default="mensual")
    banco: Mapped[str | None] = mapped_column(String(100), nullable=True)
    cuenta_bancaria: Mapped[str | None] = mapped_column(String(50), nullable=True)
    estado_laboral: Mapped[str] = mapped_column(String(20), default="activo")

    # Relación directa con el usuario (agente del call center)
    agente: Mapped["Usuario"] = relationship("Usuario", foreign_keys=[agente_id])


class Asistencia(Base):
    __tablename__ = "asistencia"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    agente_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    fecha: Mapped[date] = mapped_column(Date, nullable=False)
    hora_entrada: Mapped[time | None] = mapped_column(Time, nullable=True)
    hora_salida: Mapped[time | None] = mapped_column(Time, nullable=True)
    horas_trabajadas: Mapped[float | None] = mapped_column(Numeric(5, 2), nullable=True)
    horas_extra: Mapped[float] = mapped_column(Numeric(5, 2), default=0)
    estado: Mapped[str] = mapped_column(String(20), default="asistio")

    # Relación directa con el usuario (no con EmpleadoRRHH) usando agente_id -> usuarios.id
    usuario: Mapped["Usuario"] = relationship("Usuario", foreign_keys=[agente_id])


class Ausencia(Base):
    __tablename__ = "ausencias"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    agente_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    fecha_inicio: Mapped[date] = mapped_column(Date, nullable=False)
    fecha_fin: Mapped[date] = mapped_column(Date, nullable=False)
    tipo_ausencia: Mapped[str] = mapped_column(String(50), nullable=False)
    con_goce: Mapped[bool] = mapped_column(Boolean, default=True)

    # Relación directa con el usuario usando agente_id -> usuarios.id
    usuario: Mapped["Usuario"] = relationship("Usuario", foreign_keys=[agente_id])


class Planilla(Base):
    __tablename__ = "planilla"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    periodo: Mapped[str] = mapped_column(String(20), nullable=False)
    agente_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    salario_base: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    horas_extra: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    monto_horas_extra: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    comisiones: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    descuentos: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    salario_neto: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    fecha_pago: Mapped[date | None] = mapped_column(Date, nullable=True)
    estado: Mapped[str] = mapped_column(String(20), default="pendiente")

    # Relación directa con el usuario usando agente_id -> usuarios.id
    usuario: Mapped["Usuario"] = relationship("Usuario", foreign_keys=[agente_id])
    descuentos_detalle: Mapped[list["DescuentoRRHH"]] = relationship(back_populates="planilla")


class DescuentoRRHH(Base):
    __tablename__ = "descuentos_rrhh"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    planilla_id: Mapped[int] = mapped_column(ForeignKey("planilla.id"), nullable=False)
    tipo_descuento: Mapped[str] = mapped_column(String(50), nullable=False)
    monto: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)

    planilla: Mapped[Planilla] = relationship(back_populates="descuentos_detalle")


# ==========================
# MÓDULO DE TICKETING (EXISTENTE)
# ==========================

class Usuario(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, index=True, nullable=False)
    # Roles internos del call center, por ejemplo: "admin", "tecnico", "rrhh", "agente"
    rol: Mapped[str] = mapped_column(String(20), nullable=False)

    tecnico: Mapped["Tecnico"] = relationship(back_populates="usuario", uselist=False)
    tickets: Mapped[list["Ticket"]] = relationship(back_populates="usuario")


class Tecnico(Base):
    __tablename__ = "tecnicos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)

    usuario: Mapped[Usuario] = relationship(back_populates="tecnico")
    tickets: Mapped[list["Ticket"]] = relationship(back_populates="tecnico")


class Ticket(Base):
    __tablename__ = "tickets"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    titulo: Mapped[str] = mapped_column(String(200), nullable=False)
    descripcion: Mapped[str | None] = mapped_column(Text, nullable=True)
    estado: Mapped[str] = mapped_column(String(20), nullable=False, default="abierto")
    prioridad: Mapped[str] = mapped_column(String(20), nullable=False, default="media")

    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    tecnico_id: Mapped[int | None] = mapped_column(ForeignKey("tecnicos.id"), nullable=True)

    creado_en: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    actualizado_en: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    usuario: Mapped[Usuario] = relationship(back_populates="tickets")
    tecnico: Mapped["Tecnico"] = relationship(back_populates="tickets")


class Cliente(Base):
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)

    usuario: Mapped[Usuario] = relationship("Usuario", foreign_keys=[usuario_id])
