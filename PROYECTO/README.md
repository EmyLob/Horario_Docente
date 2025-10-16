# Proyecto de Gestión de Horarios - Flask

Este proyecto es una aplicación web para gestionar profesores, horarios y restricciones de disponibilidad.

## Requisitos

- Python 3.9 o superior
- MySQL Server corriendo localmente
- Navegador web moderno (Chrome, Edge, Firefox, etc.)

## Instalación (Windows)

1. Clona o descomprime el proyecto en una carpeta local.

2. Instala las dependencias. Abre CMD o PowerShell dentro de la carpeta del proyecto y ejecuta:

   pip install -r requirements.txt

3. Crea una base de datos MySQL llamada `proyecto`.

4. Ejecuta el script de la carpeta `BD_script` en tu gestor de base de datos (como MySQL Workbench o phpMyAdmin) para generar las tablas necesarias.

5. Verifica la configuración de conexión en `app.py` por si tienes una configuración distinta a la descrita en los pasos 3 y 4:
   ```python
   app.config['MYSQL_HOST'] = 'localhost'
   app.config['MYSQL_USER'] = 'root'
   app.config['MYSQL_PASSWORD'] = ''
   app.config['MYSQL_DB'] = 'proyecto1'
   ```

## Estructura del proyecto

- `app.py` → Punto de entrada de la aplicación.
- `db.py` → Conexión a MySQL con Flask-MySQLdb.
- `controllers/` → Blueprints y lógica de rutas (profesores, cursos, horarios, etc.).
- `models/` → (opcional) Para clases de datos o lógica de base de datos.
- `templates/` → Archivos HTML usando Jinja2.
- `static/` → Archivos JS y CSS.
- `BD_script/` → Script(s) para la base de datos.
- `requirements.txt` → Lista de dependencias necesarias.

## Ejecución

1. Desde la carpeta del proyecto, abre CMD o PowerShell y ejecuta:

   python app.py

2. Una vez iniciado el servidor, abre tu navegador en:

   http://127.0.0.1:5000/

   Te redirigirá automáticamente a la vista principal del módulo de profesores.
