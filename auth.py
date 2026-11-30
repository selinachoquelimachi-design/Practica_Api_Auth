"""Decorador de roles para proteger rutas con JWT."""
from functools import wraps

from flask import jsonify
from flask_jwt_extended import get_jwt, verify_jwt_in_request


def rol_requerido(*roles_permitidos):
    """Exige un token válido (401 si falta o expiró) y que el claim 'rol'
    esté entre los permitidos (403 en caso contrario)."""

    def decorador(funcion):
        @wraps(funcion)
        def envoltura(*args, **kwargs):
            verify_jwt_in_request()
            if get_jwt().get("rol") not in roles_permitidos:
                return jsonify({"error": "No tienes permiso para esta acción"}), 403
            return funcion(*args, **kwargs)

        return envoltura

    return decorador
