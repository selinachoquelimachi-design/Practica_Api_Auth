- **Apellidos:** Choque Limachi
- **Nombres:** Selina
- **Paralelo:** B
- **CI:** 9212109
- **Fecha:** 2026-11-30

# Práctica 3 | Autenticación y autorización con JWT en Flask

**Universidad Mayor de San Andrés – Carrera de Informática**
**Materia:** Programación Web III | **Docente:** Lic. Marcelo Aruquipa | **Auxiliar:** Enrique Rafael Fernandez Chiri

API REST de estudiantes (CRUD de la Práctica 2) protegida con JWT y control de acceso por roles (`admin`, `editor`).

## Estructura del proyecto

```
practica_api_auth/
├── app.py              # configuración de Flask y JWT, y rutas de la API
├── db.py               # conexión y acceso a datos (todo el SQL)
├── auth.py             # decorador de roles
├── crear_usuario.py    # registra usuarios con contraseña cifrada
├── academico1.sql      # base de datos exportada
├── requirements.txt
├── .env.example        # ejemplo de variables de entorno
├── README.md
└── capturas/           # capturas de Thunder Client
```

## Pasos de ejecución

1. Iniciar Apache y MySQL en XAMPP.
2. Importar `academico1.sql` en phpMyAdmin. Crea la base `academico1` con las tablas `carreras` y `estudiantes` de la Práctica 2 y la tabla `usuarios` con los usuarios de prueba.
3. Crear el entorno virtual e instalar las dependencias:
   ```
   python -m venv venv
   venv\Scripts\activate        # Linux/Mac: source venv/bin/activate
   pip install -r requirements.txt
   ```
4. Copiar `.env.example` a `.env` y definir `JWT_SECRET` y los datos de conexión a MySQL.
5. (Opcional) Registrar usuarios con contraseña cifrada:
   ```
   python crear_usuario.py
   python crear_usuario.py <usuario> <contraseña> <admin|editor>
   ```
   El primer comando crea `admin` y `editor`; el segundo, un usuario a elección.
6. Ejecutar la API:
   ```
   python app.py
   ```
   Queda disponible en http://127.0.0.1:5000

## Usuarios de prueba

| username | password | rol |
|----------|----------|-----|
| admin | admin123 | admin |
| editor | editor123 | editor |

## Rutas de la API

| Ruta | Método | Acceso |
|------|--------|--------|
| `/api/login` | POST | Público (devuelve `access_token`, expira en 30 minutos) |
| `/api/estudiantes` | GET | Público |
| `/api/estudiantes` | POST | editor, admin |
| `/api/estudiantes/<id>` | PUT | editor, admin |
| `/api/estudiantes/<id>` | DELETE | admin |

Las rutas protegidas reciben el token en el encabezado `Authorization: Bearer <access_token>`.

### Códigos de respuesta

| Código | Significado |
|--------|-------------|
| 200 / 201 | Operación exitosa / registro creado |
| 400 | Campos obligatorios faltantes o correo no válido |
| 401 | Sin token, token expirado o credenciales incorrectas |
| 403 | El rol del usuario no tiene permiso para la acción |
| 404 | El registro o la carrera no existe |
| 409 | Correo ya registrado |

## Capturas

Pruebas realizadas con Thunder Client, guardadas en la carpeta `capturas/`:

| N° | Prueba | Resultado |
|----|--------|-----------|
| 01 | Login correcto | 200 |
| 02 | GET sin token | 200 |
| 03 | POST sin token | 401 |
| 04 | POST con editor | 201 |
| 05 | DELETE con editor | 403 |
| 06 | DELETE con admin | 200 |
| 07 | Login con contraseña incorrecta | 401 |
| 08 | POST con correo repetido | 409 |
| 09 | POST con carrera inexistente | 404 |
| 10 | POST con correo inválido | 400 |
| 11 | PUT con editor | 200 |
| 12 | DELETE de un registro inexistente | 404 |