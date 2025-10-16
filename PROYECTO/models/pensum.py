from db import mysql

def obtenerTodos():
    cur = mysql.connection.cursor()
    cur.execute('''
        SELECT pensum.*, 
               programa.nombre_programa as Programa,
               estado.nombre_estado as estado
        FROM pensum 
        LEFT JOIN programa ON pensum.id_programa = programa.id_programa
        LEFT JOIN estado ON pensum.id_estado = estado.id_estado
        ORDER BY pensum.id_pensum
    ''')
    data = cur.fetchall()
    cur.close()
    return data

def obtenerTodosActivos():
    cur = mysql.connection.cursor()
    cur.execute('''
        SELECT pensum.*, 
               programa.nombre_programa as Programa,
               estado.nombre_estado as estado
        FROM pensum 
        LEFT JOIN programa ON pensum.id_programa = programa.id_programa
        LEFT JOIN estado ON pensum.id_estado = estado.id_estado
        WHERE estado.nombre_estado = %s
        ORDER BY pensum.id_pensum
    ''', ('ACTIVO',))
    data = cur.fetchall()
    cur.close()
    return data

def obtenerPorId(id):
    cur = mysql.connection.cursor()
    cur.execute('''
        SELECT pensum.*, 
               programa.nombre_programa as Programa,
               estado.nombre_estado as estado
        FROM pensum 
        LEFT JOIN programa ON pensum.id_programa = programa.id_programa
        LEFT JOIN estado ON pensum.id_estado = estado.id_estado
        WHERE pensum.id_pensum = %s
    ''', (id,))
    data = cur.fetchall()
    cur.close()
    return data

def guardar(id_programa, creditos, id_estado):
    cur = mysql.connection.cursor()
    cur.execute(
        'INSERT INTO pensum (id_programa, creditos, id_estado) VALUES (%s, %s, %s)', 
        (id_programa, creditos, id_estado)
    )
    mysql.connection.commit()
    cur.close()

def editar(id, id_programa, creditos, id_estado):
    cur = mysql.connection.cursor()
    cur.execute(
        'UPDATE pensum SET id_programa = %s, creditos = %s, id_estado = %s WHERE id_pensum = %s', 
        (id_programa, creditos, id_estado, id)
    )
    mysql.connection.commit()
    cur.close()

def tieneCursosAsociados(id_pensum):
    cur = mysql.connection.cursor()
    cur.execute('SELECT COUNT(*) as total FROM curso WHERE id_pensum = %s', (id_pensum,))
    result = cur.fetchone()
    cur.close()
    return result['total'] > 0

def desactivar(id):
    cur = mysql.connection.cursor()
    # Cambiar estado a INACTIVO (ID 101 según tu base de datos)
    cur.execute('UPDATE pensum SET id_estado = 101 WHERE id_pensum = %s', (id,))
    mysql.connection.commit()
    cur.close()

def eliminar(id):
    cur = mysql.connection.cursor()
    # 1. Obtener todos los cursos del pensum
    cur.execute('SELECT id_curso FROM curso WHERE id_pensum = %s', (id,))
    cursos = cur.fetchall()
    
    # 2. Eliminar horarios de cada curso
    for curso in cursos:
        # Acceso compatible con tuplas Y diccionarios
        id_curso = curso['id_curso'] if isinstance(curso, dict) else curso[0]
        cur.execute('DELETE FROM horario_profesor WHERE id_curso = %s', (id_curso,))
    
    # 3. Eliminar cursos del pensum
    cur.execute('DELETE FROM curso WHERE id_pensum = %s', (id,))
    
    # 4. Eliminar el pensum
    cur.execute('DELETE FROM pensum WHERE id_pensum = %s', (id,))
    mysql.connection.commit()
    cur.close()