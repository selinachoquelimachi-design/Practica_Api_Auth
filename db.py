"""Conexión y acceso a datos (todo el SQL del proyecto)."""
import os

import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "academico1"),
    )


def _query(sql, params=(), fetch="all", commit=False):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql, params)
        if commit:
            conn.commit()
            return cursor.lastrowid if cursor.lastrowid else cursor.rowcount
        if fetch == "one":
            return cursor.fetchone()
        return cursor.fetchall()
    finally:
        conn.close()


# ---------- Estudiantes ----------
_SELECT_EST = (
    "SELECT e.id, e.nombre, e.apellido, e.correo, e.carrera_id, "
    "c.nombre AS carrera FROM estudiantes e "
    "JOIN carreras c ON c.id = e.carrera_id"
)


def listar_estudiantes():
    return _query(_SELECT_EST + " ORDER BY e.id")


def obtener_estudiante(est_id):
    return _query(_SELECT_EST + " WHERE e.id = %s", (est_id,), fetch="one")


def existe_carrera(carrera_id):
    return _query("SELECT id FROM carreras WHERE id = %s", (carrera_id,), fetch="one") is not None


def correo_en_uso(correo, excluir_id=None):
    if excluir_id is None:
        row = _query("SELECT id FROM estudiantes WHERE correo = %s", (correo,), fetch="one")
    else:
        row = _query(
            "SELECT id FROM estudiantes WHERE correo = %s AND id <> %s",
            (correo, excluir_id), fetch="one",
        )
    return row is not None


def crear_estudiante(nombre, apellido, correo, carrera_id):
    return _query(
        "INSERT INTO estudiantes (nombre, apellido, correo, carrera_id) VALUES (%s, %s, %s, %s)",
        (nombre, apellido, correo, carrera_id), commit=True,
    )


def editar_estudiante(est_id, nombre, apellido, correo, carrera_id):
    return _query(
        "UPDATE estudiantes SET nombre=%s, apellido=%s, correo=%s, carrera_id=%s WHERE id=%s",
        (nombre, apellido, correo, carrera_id, est_id), commit=True,
    )


def eliminar_estudiante(est_id):
    return _query("DELETE FROM estudiantes WHERE id = %s", (est_id,), commit=True)


# ---------- Usuarios ----------
def obtener_usuario(username):
    return _query(
        "SELECT id, username, password_hash, rol FROM usuarios WHERE username = %s",
        (username,), fetch="one",
    )


def crear_usuario(username, password_hash, rol):
    return _query(
        "INSERT INTO usuarios (username, password_hash, rol) VALUES (%s, %s, %s)",
        (username, password_hash, rol), commit=True,
    )
