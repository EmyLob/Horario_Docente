from db import mysql

def obtenerTodos():
    cur = mysql.connection.cursor()
    cur.execute('''
        SELECT profesor.*,
               estado.nombre_estado as estado
        FROM profesor
        LEFT JOIN estado ON profesor.idEstado = estado.id_estado
        ORDER BY profesor.id_profesor
    ''')
    data = cur.fetchall()
    cur.close()
    return data

def obtenerTodosActivos():
    cur = mysql.connection.cursor()
    cur.execute('''
        SELECT profesor.*,
               estado.nombre_estado as estado
        FROM profesor
        LEFT JOIN estado ON profesor.idEstado = estado.id_estado
        WHERE estado.nombre_estado = %s
        ORDER BY profesor.id_profesor
    ''', ('Activo',))
    data = cur.fetchall()
    cur.close()
    return data

def obtenerPorId(id):
    cur = mysql.connection.cursor()
    cur.execute('''
        SELECT profesor.*,
               estado.nombre_estado as estado
        FROM profesor
        LEFT JOIN estado ON profesor.idEstado = estado.id_estado
        WHERE profesor.id_profesor = %s
    ''', (id,))
    data = cur.fetchall()
    cur.close()
    return data

def guardar(nombre, apellido, telefono, correo, direccion, idEstado):
    cur = mysql.connection.cursor()
    cur.execute(
        'INSERT INTO profesor (nombre, apellido, telefono, correo_electronico, direccion, idEstado) VALUES (%s, %s, %s, %s, %s, %s)',
        (nombre, apellido, telefono, correo, direccion, idEstado)
    )
    mysql.connection.commit()
    cur.close()

def editar(id, nombre, apellido, telefono, correo, direccion, idEstado):
    cur = mysql.connection.cursor()
    cur.execute(
        'UPDATE profesor SET nombre = %s, apellido = %s, telefono = %s, correo_electronico = %s, direccion = %s, idEstado = %s WHERE id_profesor = %s',
        (nombre, apellido, telefono, correo, direccion, idEstado, id)
    )
    mysql.connection.commit()
    cur.close()

def tieneRestricciones(id_profesor):
    """Verifica si el profesor tiene restricciones asociadas"""
    cur = mysql.connection.cursor()
    cur.execute('SELECT COUNT(*) as count FROM restriccion WHERE id_profesor = %s', (id_profesor,))
    result = cur.fetchone()
    cur.close()
    return result['count'] > 0 if result else False

def eliminar(id):
    cur = mysql.connection.cursor()
    try:
        # 1. Eliminar restricciones
        cur.execute('DELETE FROM restriccion WHERE id_profesor = %s', (id,))
        # 2. Eliminar horarios
        cur.execute('DELETE FROM horario_profesor WHERE id_profesor = %s', (id,))
        # 3. Eliminar profesor
        cur.execute('DELETE FROM profesor WHERE id_profesor = %s', (id,))
        mysql.connection.commit()
    except Exception as e:
        mysql.connection.rollback()
        print(f"Error: {e}")
    finally:
        cur.close()