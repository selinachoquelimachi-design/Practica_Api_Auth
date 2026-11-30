- **Apellidos:** (completar)
- **Nombres:** (completar)
- **Paralelo:** B
- **CI:** (completar)
- **Fecha:** 2026-11-30

# Práctica 3 | Autenticación y autorización con JWT en Flask

API REST de estudiantes (Práctica 2) protegida con JWT y roles (`admin`, `editor`).

## Pasos de ejecución
1. Importar `academico1.sql` en phpMyAdmin (crea `academico1` con `carreras` y `estudiantes` de la Práctica 2, más `usuarios` con los usuarios de prueba).
2. Crear el entorno e instalar dependencias:
   ```
   python -m venv venv
   venv\Scripts\activate        # Linux/Mac: source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Copiar `.env.example` a `.env` y ajustar `JWT_SECRET` y los datos de conexión.
4. (Opcional) Registrar usuarios con contraseña cifrada: `python crear_usuario.py` (crea `admin` y `editor`) o `python crear_usuario.py <user> <pass> <admin|editor>`.
5. Ejecutar: `python app.py` → http://127.0.0.1:5000

## Usuarios de prueba
| username | password | rol |
|----------|----------|-----|
| admin | admin123 | admin |
| editor | editor123 | editor |

## Rutas
| Ruta | Método | Acceso |
|------|--------|--------|
| /api/login | POST | Público (devuelve `access_token`, expira en 30 min) |
| /api/estudiantes | GET | Público |
| /api/estudiantes | POST | editor, admin |
| /api/estudiantes/<id> | PUT | editor, admin |
| /api/estudiantes/<id> | DELETE | admin |

Usar el token en Thunder Client: pestaña Auth → Bearer → pegar el `access_token`.

Códigos: 400 (datos inválidos), 401 (sin token / credenciales incorrectas), 403 (rol sin permiso), 404 (no existe), 409 (correo repetido).

## Capturas
Colocar en `capturas/` las capturas de Thunder Client (login, GET, POST, PUT, DELETE y los casos 401/403).
