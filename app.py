"""Configuración de Flask y JWT, y rutas de la API."""
import os
import re
from datetime import timedelta

from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_jwt_extended import JWTManager, create_access_token
from werkzeug.security import check_password_hash

import db
from auth import rol_requerido

load_dotenv()

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=30)
jwt = JWTManager(app)

CORREO_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
CAMPOS = ("nombre", "apellido", "correo", "carrera_id")


def validar_estudiante(data, est_id=None):
    """Devuelve (respuesta_error, codigo) o (None, None) si todo es válido."""
    if not isinstance(data, dict):
        return {"error": "Se esperaba un cuerpo JSON"}, 400
    faltantes = [c for c in CAMPOS if data.get(c) in (None, "")]
    if faltantes:
        return {"error": "Campos obligatorios faltantes", "campos": faltantes}, 400
    if not CORREO_RE.match(str(data["correo"])):
        return {"error": "Correo no válido"}, 400
    if not isinstance(data["carrera_id"], int) or isinstance(data["carrera_id"], bool):
        return {"error": "carrera_id debe ser un entero"}, 400
    if db.correo_en_uso(data["correo"], est_id):
        return {"error": "El correo ya está registrado"}, 409
    if not db.existe_carrera(data["carrera_id"]):
        return {"error": "La carrera no existe"}, 404
    return None, None


# ---------- Autenticación ----------
@app.post("/api/login")
def login():
    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")
    if not username or not password:
        return jsonify({"error": "username y password son obligatorios"}), 400
    usuario = db.obtener_usuario(username)
    if not usuario or not check_password_hash(usuario["password_hash"], password):
        return jsonify({"error": "Credenciales incorrectas"}), 401
    token = create_access_token(
        identity=usuario["username"], additional_claims={"rol": usuario["rol"]}
    )
    return jsonify({"access_token": token}), 200


# ---------- CRUD de estudiantes ----------
@app.get("/api/estudiantes")
def listar_estudiantes():
    return jsonify(db.listar_estudiantes()), 200


@app.post("/api/estudiantes")
@rol_requerido("editor", "admin")
def crear_estudiante():
    data = request.get_json(silent=True)
    error, codigo = validar_estudiante(data)
    if error:
        return jsonify(error), codigo
    nuevo_id = db.crear_estudiante(
        data["nombre"], data["apellido"], data["correo"], data["carrera_id"]
    )
    return jsonify(db.obtener_estudiante(nuevo_id)), 201


@app.put("/api/estudiantes/<int:id>")
@rol_requerido("editor", "admin")
def editar_estudiante(id):
    if not db.obtener_estudiante(id):
        return jsonify({"error": "Estudiante no encontrado"}), 404
    data = request.get_json(silent=True)
    error, codigo = validar_estudiante(data, est_id=id)
    if error:
        return jsonify(error), codigo
    db.editar_estudiante(
        id, data["nombre"], data["apellido"], data["correo"], data["carrera_id"]
    )
    return jsonify(db.obtener_estudiante(id)), 200


@app.delete("/api/estudiantes/<int:id>")
@rol_requerido("admin")
def eliminar_estudiante(id):
    if not db.obtener_estudiante(id):
        return jsonify({"error": "Estudiante no encontrado"}), 404
    db.eliminar_estudiante(id)
    return jsonify({"mensaje": "Estudiante eliminado"}), 200


if __name__ == "__main__":
    app.run(debug=True)
