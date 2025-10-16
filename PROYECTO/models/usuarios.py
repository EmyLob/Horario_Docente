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