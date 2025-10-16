# ============================================
# routes/auth.py - Blueprint de Autenticación
# ============================================
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models import usuarios as usuarios_model
from werkzeug.security import check_password_hash
import re

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    # Si ya está autenticado, redirigir al dashboard
    if 'user_credentials' in session:
        return redirect(url_for('profesor.index'))
    
    if request.method == 'GET':
        return render_template('auth/login.html')
    
    # Procesar login POST
    usuario = request.form.get('usuario', '').strip()
    contrasena = request.form.get('contrasena', '')
    
    # Validación básica
    if not usuario or not contrasena:
        flash('Por favor ingrese usuario y contraseña', 'warning')
        return render_template('auth/login.html')
    
    # Buscar usuario en la base de datos
    user = usuarios_model.obtenerPorUsuario(usuario)
    
    # Debug (ELIMINAR EN PRODUCCIÓN)
    print(f"[DEBUG] Usuario buscado: {usuario}")
    print(f"[DEBUG] Usuario encontrado: {user is not None}")
    
    # Verificar credenciales
    if user is None:
        flash('Usuario no encontrado', 'danger')
        return render_template('auth/login.html')
    
    # Verificar si la cuenta está activa
    # NOTA: 102 = Activo, 101 = Inactivo (según tu base de datos)
    if user.get('idEstado') == 101:  # 101 es "inactivo"
        flash('Cuenta desactivada. Contacte al administrador', 'warning')
        return render_template('auth/login.html')
    
    # Verificar contraseña (con hash)
    if check_password_hash(user['contrasena'], contrasena):
        # Login exitoso
        session.permanent = True
        session['user_credentials'] = {
            'id': user['id_usuario'],
            'nombre': user['nombre'],
            'usuario': user['usuario']
        }
        
        flash(f'Bienvenido, {user["nombre"]}!', 'success')
        return redirect(url_for('profesor.index'))
    else:
        # Contraseña incorrecta
        flash('Contraseña incorrecta', 'danger')
        return render_template('auth/login.html')

@auth.route('/logout', methods=['GET'])
def logout():
    nombre = session.get('user_credentials', {}).get('nombre', 'Usuario')
    session.clear()
    flash(f'Hasta pronto, {nombre}. Sesión cerrada con éxito', 'success')
    return redirect(url_for('auth.login'))


# ============================================
# models/usuarios.py - Modelo de Usuarios
# ============================================
from db import mysql
import MySQLdb.cursors
from werkzeug.security import generate_password_hash

def obtenerPorUsuario(usuario):
    """Obtiene un usuario por su nombre de usuario."""
    cur = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    try:
        cur.execute('SELECT * FROM usuarios WHERE usuario = %s', (usuario,))
        data = cur.fetchone()
        return data
    finally:
        cur.close()

def obtenerTodos():
    """Obtiene todos los usuarios."""
    cur = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    try:
        cur.execute('SELECT id_usuario, usuario, nombre, idEstado FROM usuarios')
        usuarios = cur.fetchall()
        return usuarios
    finally:
        cur.close()

def crear(usuario, nombre, contrasena, id_estado=101):
    """Crea un nuevo usuario con contraseña hasheada."""
    cur = mysql.connection.cursor()
    try:
        contrasena_hash = generate_password_hash(contrasena)
        cur.execute('''
            INSERT INTO usuarios (usuario, nombre, contrasena, idEstado) 
            VALUES (%s, %s, %s, %s)
        ''', (usuario, nombre, contrasena_hash, id_estado))
        mysql.connection.commit()
        return True, "Usuario creado exitosamente"
    except Exception as e:
        mysql.connection.rollback()
        return False, f"Error al crear usuario: {str(e)}"
    finally:
        cur.close()

def actualizarContrasena(id_usuario, nueva_contrasena):
    """Actualiza la contraseña de un usuario."""
    cur = mysql.connection.cursor()
    try:
        contrasena_hash = generate_password_hash(nueva_contrasena)
        cur.execute('''
            UPDATE usuarios 
            SET contrasena = %s 
            WHERE id_usuario = %s
        ''', (contrasena_hash, id_usuario))
        mysql.connection.commit()
        return True, "Contraseña actualizada exitosamente"
    except Exception as e:
        mysql.connection.rollback()
        return False, f"Error al actualizar contraseña: {str(e)}"
    finally:
        cur.close()


# ============================================
# utils/decorators.py - Decorador de seguridad
# ============================================
from functools import wraps
from flask import session, redirect, url_for, flash

def login_required(f):
    """Decorador para proteger rutas que requieren autenticación."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_credentials' not in session:
            flash('Debe iniciar sesión para acceder a esta página', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """Decorador para rutas que requieren permisos de administrador."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_credentials' not in session:
            flash('Debe iniciar sesión', 'warning')
            return redirect(url_for('auth.login'))
        
        # Aquí puedes agregar lógica adicional para verificar roles
        # Por ejemplo: if session['user_credentials'].get('rol') != 'admin':
        
        return f(*args, **kwargs)
    return decorated_function