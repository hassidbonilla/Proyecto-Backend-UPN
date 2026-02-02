"""Seed de datos para la base de 21 tablas.

Ejecuta:
    python seed.py

Asume que:
- app.db ya existe (al menos con las tablas base)
- Se ejecuta desde la carpeta Backend del proyecto de 21 tablas
"""

from datetime import datetime
from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "app.db"

# ==========================
# DDL para las 9 tablas adicionales (si no existen)
# ==========================

DDL_EXTRAS = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS areas_soporte (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE,
    descripcion TEXT,
    estado TEXT NOT NULL DEFAULT 'activo'
);

CREATE TABLE IF NOT EXISTS categorias_tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE,
    descripcion TEXT,
    estado TEXT NOT NULL DEFAULT 'activo'
);

CREATE TABLE IF NOT EXISTS subcategorias_tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    categoria_id INTEGER NOT NULL,
    nombre TEXT NOT NULL,
    descripcion TEXT,
    estado TEXT NOT NULL DEFAULT 'activo',
    FOREIGN KEY (categoria_id) REFERENCES categorias_tickets(id)
);

CREATE TABLE IF NOT EXISTS estados_tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE,
    descripcion TEXT,
    es_final INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS slas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE,
    descripcion TEXT,
    tiempo_respuesta_minutos INTEGER NOT NULL,
    tiempo_resolucion_minutos INTEGER NOT NULL,
    activo INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS historial_tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id INTEGER NOT NULL,
    usuario_id INTEGER NOT NULL,
    estado_anterior TEXT,
    estado_nuevo TEXT,
    tecnico_anterior_id INTEGER,
    tecnico_nuevo_id INTEGER,
    fecha_cambio DATETIME DEFAULT CURRENT_TIMESTAMP,
    comentario TEXT,
    FOREIGN KEY (ticket_id) REFERENCES tickets(id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (tecnico_anterior_id) REFERENCES tecnicos(id),
    FOREIGN KEY (tecnico_nuevo_id) REFERENCES tecnicos(id)
);

CREATE TABLE IF NOT EXISTS comentarios_tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id INTEGER NOT NULL,
    usuario_id INTEGER NOT NULL,
    mensaje TEXT NOT NULL,
    es_interno INTEGER NOT NULL DEFAULT 0,
    creado_en DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (ticket_id) REFERENCES tickets(id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

CREATE TABLE IF NOT EXISTS adjuntos_tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id INTEGER NOT NULL,
    nombre_archivo TEXT NOT NULL,
    ruta_archivo TEXT NOT NULL,
    tipo_mime TEXT,
    subido_por_id INTEGER NOT NULL,
    creado_en DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (ticket_id) REFERENCES tickets(id),
    FOREIGN KEY (subido_por_id) REFERENCES usuarios(id)
);

CREATE TABLE IF NOT EXISTS llamadas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER NOT NULL,
    agente_id INTEGER NOT NULL,
    ticket_id INTEGER,
    fecha_hora DATETIME DEFAULT CURRENT_TIMESTAMP,
    duracion_segundos INTEGER DEFAULT 0,
    resultado TEXT,
    notas TEXT,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id),
    FOREIGN KEY (agente_id) REFERENCES usuarios(id),
    FOREIGN KEY (ticket_id) REFERENCES tickets(id)
);
"""


# ==========================
# Configuración de usuarios y roles
# ==========================

USERS_CONFIG = [
    ("Jonas Vidal",      "jonas.vidal@example.com",          "admin"),
    ("Hector Guzman",    "hector.guzman@example.com",        "rrhh"),
    ("Andre Turcios",    "andre.turcios@example.com",        "supervisor"),
    ("Marcela Lavaire",  "marcela.lavaire@example.com",      "agente"),
    ("Genesis Espinal",  "genesis.espinal@example.com",      "agente"),
    ("Luis Alvarado",    "luis.alvarado@example.com",        "tecnico"),
    ("Mario Velasquez",  "mario.velasquez@example.com",      "tecnico"),
    ("Omar Bonilla",     "omar.bonilla@example.com",         "tecnico"),
    ("Sarahi Melgar",    "sarahi.melgar@example.com",        "tecnico"),
    ("Irma Lagos",       "irma.lagos@example.com",           "tecnico"),
]


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def table_count(conn, table_name: str) -> int:
    (n,) = conn.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()
    return n


def ensure_extra_tables(conn):
    """Crea las 9 tablas adicionales si no existen."""
    conn.executescript(DDL_EXTRAS)
    conn.commit()


# ---------- ÁREAS DE SOPORTE ----------

def seed_areas_soporte(conn):
    if table_count(conn, "areas_soporte") > 0:
        return

    areas = [
        ("Soporte Nivel 1", "Incidencias básicas"),
        ("Soporte Nivel 2", "Incidencias avanzadas"),
        ("Infraestructura", "Servidores, redes y HW"),
    ]
    conn.executemany(
        "INSERT INTO areas_soporte (nombre, descripcion, estado) VALUES (?, ?, 'activo')",
        areas,
    )
    conn.commit()


# ---------- USUARIOS / TECNICOS ----------

def seed_usuarios_y_tecnicos(conn):
    if table_count(conn, "usuarios") > 0:
        return

    conn.executemany(
        "INSERT INTO usuarios (nombre, email, rol) VALUES (?, ?, ?)",
        USERS_CONFIG,
    )
    conn.commit()

    cur = conn.execute(
        "SELECT id FROM usuarios WHERE rol = 'tecnico' ORDER BY id"
    )
    tecnico_user_ids = [row[0] for row in cur.fetchall()]

    for uid in tecnico_user_ids:
        conn.execute("INSERT INTO tecnicos (usuario_id) VALUES (?)", (uid,))
    conn.commit()


# ---------- CLIENTES ----------

def seed_clientes(conn):
    """Crea clientes según el esquema actual (id, usuario_id).

    Para este proyecto, la tabla clientes solo tiene:
      - id
      - usuario_id (FK a usuarios.id)

    Por eso:
    1) Creamos usuarios con rol = 'cliente'.
    2) Insertamos en clientes apuntando a esos usuarios.
    """

    if table_count(conn, "clientes") > 0:
        return

    clientes_usuarios = [
        ("Carlos Rodriguez",  "carlos.rodriguez@clientes.com"),
        ("Laura Flores",      "laura.flores@clientes.com"),
        ("Estela Bustamante", "estela.bustamante@clientes.com"),
        ("Nadya Oseguera",    "nadya.oseguera@clientes.com"),
    ]

    # Crear usuarios con rol 'cliente'
    for nombre, email in clientes_usuarios:
        conn.execute(
            "INSERT INTO usuarios (nombre, email, rol) VALUES (?, ?, 'cliente')",
            (nombre, email),
        )
    conn.commit()

    # Crear registros en clientes apuntando a esos usuarios
    cur = conn.execute(
        "SELECT id FROM usuarios WHERE rol = 'cliente' ORDER BY id"
    )
    cliente_user_ids = [row[0] for row in cur.fetchall()]

    for uid in cliente_user_ids:
        conn.execute("INSERT INTO clientes (usuario_id) VALUES (?)", (uid,))
    conn.commit()


# ---------- CATÁLOGOS DE TICKETS ----------

def seed_catalogos_tickets(conn):
    if table_count(conn, "categorias_tickets") == 0:
        categorias = [
            ("Soporte Técnico", "Problemas generales de TI"),
            ("Redes", "Conectividad y WiFi"),
            ("Sistemas", "Aplicaciones internas"),
            ("Facturación", "Pagos y cobros"),
        ]
        conn.executemany(
            """
            INSERT INTO categorias_tickets (nombre, descripcion, estado)
            VALUES (?, ?, 'activo')
            """,
            categorias,
        )
        conn.commit()

    if table_count(conn, "subcategorias_tickets") == 0:
        cur = conn.execute(
            "SELECT id, nombre FROM categorias_tickets ORDER BY id"
        )
        rows = cur.fetchall()
        subcats = []
        for cid, nombre in rows:
            subcats.append(
                (cid, f"{nombre} - Opción 1", f"Primera subcategoría de {nombre}")
            )
            subcats.append(
                (cid, f"{nombre} - Opción 2", f"Segunda subcategoría de {nombre}")
            )
        conn.executemany(
            """
            INSERT INTO subcategorias_tickets (categoria_id, nombre, descripcion, estado)
            VALUES (?, ?, ?, 'activo')
            """,
            subcats,
        )
        conn.commit()

    if table_count(conn, "estados_tickets") == 0:
        estados = [
            ("abierto", "Ticket recién creado", 0),
            ("en_proceso", "En atención", 0),
            ("resuelto", "Solución aplicada", 1),
            ("cerrado", "Ticket cerrado", 1),
        ]
        conn.executemany(
            """
            INSERT INTO estados_tickets (nombre, descripcion, es_final)
            VALUES (?, ?, ?)
            """,
            estados,
        )
        conn.commit()

    if table_count(conn, "slas") == 0:
        slas = [
            ("Baja 24h", "Prioridad baja - respuesta en 24h", 60 * 24, 60 * 24, 1),
            ("Media 8h", "Prioridad media - respuesta en 8h", 60 * 8, 60 * 12, 1),
            ("Alta 2h",  "Prioridad alta - respuesta en 2h",  60 * 2, 60 * 4, 1),
        ]
        conn.executemany(
            """
            INSERT INTO slas (nombre, descripcion,
                              tiempo_respuesta_minutos,
                              tiempo_resolucion_minutos,
                              activo)
            VALUES (?, ?, ?, ?, ?)
            """,
            slas,
        )
        conn.commit()


# ---------- RRHH: EMPLEADOS, ASISTENCIA, AUSENCIAS, PLANILLA ----------

def seed_empleados_rrhh(conn):
    """Crea registros de empleados_rrhh para algunos usuarios internos.

    Usamos usuarios que no son 'cliente' (admin, rrhh, supervisor, agente, tecnico)
    y les asignamos información básica de contrato y salario.
    """

    if table_count(conn, "empleados_rrhh") > 0:
        return

    cur = conn.execute(
        "SELECT id, rol FROM usuarios WHERE rol != 'cliente' ORDER BY id"
    )
    usuarios = cur.fetchall()
    if not usuarios:
        return

    empleados_rows = []
    for idx, (user_id, rol) in enumerate(usuarios):
        # Salario base según rol (sólo ejemplo)
        if rol == "admin":
            salario = 30000
        elif rol == "supervisor":
            salario = 22000
        elif rol == "rrhh":
            salario = 20000
        elif rol == "tecnico":
            salario = 18000
        else:  # agente u otros
            salario = 15000

        empleados_rows.append(
            (
                user_id,                  # agente_id
                "indefinido",            # tipo_contrato
                "2025-01-01",            # fecha_inicio
                None,                     # fecha_fin
                float(salario),           # salario_mensual
                "mensual",               # forma_pago
                "Banco Demo",            # banco
                f"000-{idx+1:04d}",      # cuenta_bancaria
                "activo",                # estado_laboral
            )
        )

    conn.executemany(
        """
        INSERT INTO empleados_rrhh
        (agente_id, tipo_contrato, fecha_inicio, fecha_fin,
         salario_mensual, forma_pago, banco, cuenta_bancaria, estado_laboral)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        empleados_rows,
    )
    conn.commit()


def seed_asistencia_y_ausencias(conn):
    """Crea registros simples de asistencia y ausencias para algunos usuarios."""

    if table_count(conn, "asistencia") == 0:
        cur = conn.execute("SELECT id FROM usuarios ORDER BY id")
        usuarios_ids = [row[0] for row in cur.fetchall()]
        asist_rows = []
        for idx, uid in enumerate(usuarios_ids[:10]):
            fecha = f"2025-01-{idx+1:02d}"
            asist_rows.append(
                (
                    uid,
                    fecha,
                    "08:00:00",   # hora_entrada
                    "17:00:00",   # hora_salida
                    8.0,           # horas_trabajadas
                    0.0,           # horas_extra
                    "asistio",    # estado
                )
            )

        conn.executemany(
            """
            INSERT INTO asistencia
            (agente_id, fecha, hora_entrada, hora_salida,
             horas_trabajadas, horas_extra, estado)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            asist_rows,
        )
        conn.commit()

    if table_count(conn, "ausencias") == 0:
        cur = conn.execute("SELECT id FROM usuarios ORDER BY id")
        usuarios_ids = [row[0] for row in cur.fetchall()]
        if usuarios_ids:
            # Marcamos una ausencia para el segundo usuario
            ausencia = (
                usuarios_ids[1],    # agente_id
                "2025-01-10",      # fecha_inicio
                "2025-01-10",      # fecha_fin
                "enfermedad",      # tipo_ausencia
                1,                  # con_goce (True)
            )
            conn.execute(
                """
                INSERT INTO ausencias
                (agente_id, fecha_inicio, fecha_fin, tipo_ausencia, con_goce)
                VALUES (?, ?, ?, ?, ?)
                """,
                ausencia,
            )
            conn.commit()


def seed_planilla_y_descuentos(conn):
    """Crea una planilla básica y descuentos para algunos usuarios."""

    if table_count(conn, "planilla") > 0:
        return

    cur = conn.execute(
        "SELECT id, rol FROM usuarios WHERE rol != 'cliente' ORDER BY id"
    )
    usuarios = cur.fetchall()
    if not usuarios:
        return

    periodo = "2025-01"
    planilla_rows = []
    for user_id, rol in usuarios:
        if rol == "admin":
            salario_base = 30000
        elif rol == "supervisor":
            salario_base = 22000
        elif rol == "rrhh":
            salario_base = 20000
        elif rol == "tecnico":
            salario_base = 18000
        else:
            salario_base = 15000

        horas_extra = 10.0 if rol == "tecnico" else 0.0
        monto_horas_extra = horas_extra * 100.0
        comisiones = 500.0 if rol in {"agente", "tecnico"} else 0.0
        descuentos = 500.0
        salario_neto = salario_base + monto_horas_extra + comisiones - descuentos

        planilla_rows.append(
            (
                periodo,
                user_id,
                float(salario_base),
                horas_extra,
                monto_horas_extra,
                comisiones,
                descuentos,
                salario_neto,
                None,          # fecha_pago
                "pagado",     # estado
            )
        )

    conn.executemany(
        """
        INSERT INTO planilla
        (periodo, agente_id, salario_base, horas_extra, monto_horas_extra,
         comisiones, descuentos, salario_neto, fecha_pago, estado)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        planilla_rows,
    )
    conn.commit()

    # Descuentos por cada planilla
    cur = conn.execute("SELECT id FROM planilla")
    planilla_ids = [row[0] for row in cur.fetchall()]
    desc_rows = []
    for pid in planilla_ids:
        desc_rows.append((pid, "Seguro social", 300.0))
        desc_rows.append((pid, "Impuesto", 200.0))

    conn.executemany(
        """
        INSERT INTO descuentos_rrhh (planilla_id, tipo_descuento, monto)
        VALUES (?, ?, ?)
        """,
        desc_rows,
    )
    conn.commit()


# ---------- TICKETS + HISTORIAL + COMENTARIOS + LLAMADAS + ADJUNTOS ----------

def seed_tickets_y_relacionados(conn):
    if table_count(conn, "tickets") > 0:
        return

    cur = conn.execute("SELECT id FROM usuarios ORDER BY id")
    usuarios = [row[0] for row in cur.fetchall()]
    if not usuarios:
        print("No hay usuarios, ejecuta primero seed_usuarios_y_tecnicos.")
        return

    creador_id = usuarios[0]

    cur = conn.execute("SELECT id FROM tecnicos ORDER BY id")
    tecnicos = [row[0] for row in cur.fetchall()]
    if not tecnicos:
        print("No hay tecnicos, ejecuta primero seed_usuarios_y_tecnicos.")
        return

    cur = conn.execute("SELECT id FROM clientes ORDER BY id")
    clientes = [row[0] for row in cur.fetchall()]
    if not clientes:
        print("No hay clientes, ejecuta primero seed_clientes.")
        return

    now = datetime.utcnow().isoformat(sep=" ")

    ticket_ids = []
    for i in range(10):
        titulo = f"Incidencia #{i + 1}"
        desc = f"Descripción de la incidencia {i + 1}"
        estado = "abierto"
        prioridad = ["baja", "media", "alta"][i % 3]
        tecnico_id = tecnicos[i % len(tecnicos)]

        cur = conn.execute(
            """
            INSERT INTO tickets
            (titulo, descripcion, estado, prioridad,
             usuario_id, tecnico_id, creado_en, actualizado_en)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (titulo, desc, estado, prioridad,
             creador_id, tecnico_id, now, now),
        )
        ticket_ids.append(cur.lastrowid)

    conn.commit()

    for idx, ticket_id in enumerate(ticket_ids):
        conn.execute(
            """
            INSERT INTO historial_tickets
            (ticket_id, usuario_id, estado_anterior, estado_nuevo,
             tecnico_anterior_id, tecnico_nuevo_id, fecha_cambio, comentario)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                ticket_id,
                creador_id,
                None,
                "abierto",
                None,
                tecnicos[idx % len(tecnicos)],
                now,
                "Ticket creado",
            ),
        )

        conn.execute(
            """
            INSERT INTO comentarios_tickets
            (ticket_id, usuario_id, mensaje, es_interno, creado_en)
            VALUES (?, ?, ?, ?, ?)
            """,
            (ticket_id, creador_id, "Comentario inicial del admin", 1, now),
        )
        conn.execute(
            """
            INSERT INTO comentarios_tickets
            (ticket_id, usuario_id, mensaje, es_interno, creado_en)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                ticket_id,
                tecnicos[idx % len(tecnicos)],
                "Comentario del técnico sobre el diagnóstico",
                0,
                now,
            ),
        )

        conn.execute(
            """
            INSERT INTO adjuntos_tickets
            (ticket_id, nombre_archivo, ruta_archivo,
             tipo_mime, subido_por_id, creado_en)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                ticket_id,
                f"log_{ticket_id}.txt",
                f"/archivos/tickets/{ticket_id}/log_{ticket_id}.txt",
                "text/plain",
                creador_id,
                now,
            ),
        )

        if idx % 2 == 0:
            cliente_id = clientes[idx % len(clientes)]
            conn.execute(
                """
                INSERT INTO llamadas
                (cliente_id, agente_id, ticket_id,
                 fecha_hora, duracion_segundos, resultado, notas)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    cliente_id,
                    tecnicos[idx % len(tecnicos)],
                    ticket_id,
                    now,
                    300 + idx * 10,
                    "contactado",
                    "Llamada de seguimiento",
                ),
            )

    conn.commit()


def main():
    print(f"Usando base de datos: {DB_PATH}")
    conn = get_conn()
    try:
        ensure_extra_tables(conn)
        seed_areas_soporte(conn)
        seed_usuarios_y_tecnicos(conn)
        seed_clientes(conn)
        seed_empleados_rrhh(conn)
        seed_asistencia_y_ausencias(conn)
        seed_planilla_y_descuentos(conn)
        seed_catalogos_tickets(conn)
        seed_tickets_y_relacionados(conn)
        print("Seed completado correctamente.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
