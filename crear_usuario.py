"""Registra usuarios con la contraseña cifrada (generate_password_hash).

Uso:
    python crear_usuario.py                 -> crea admin y editor de prueba
    python crear_usuario.py <user> <pass> <admin|editor>
"""
import sys

from werkzeug.security import generate_password_hash

import db


def registrar(username, password, rol):
    if rol not in ("admin", "editor"):
        print("El rol debe ser 'admin' o 'editor'")
        return
    if db.obtener_usuario(username):
        print(f"El usuario '{username}' ya existe, se omite.")
        return
    db.crear_usuario(username, generate_password_hash(password), rol)
    print(f"Usuario '{username}' ({rol}) creado.")


if __name__ == "__main__":
    if len(sys.argv) == 4:
        registrar(sys.argv[1], sys.argv[2], sys.argv[3])
    else:
        registrar("admin", "admin123", "admin")
        registrar("editor", "editor123", "editor")
