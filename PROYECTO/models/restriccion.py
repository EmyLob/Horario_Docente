from db import mysql
from MySQLdb.cursors import DictCursor

def obtenerTodos():
    cur = mysql.connection.cursor(DictCursor)  # Cambiado a DictCursor
    cur.execute("""
        SELECT
            R.id_restriccion,
            COALESCE(R.periodo, '') AS periodo,
            COALESCE(R.dia_semana, '') AS dia_semana,
            F.id_franja,
            COALESCE(F.hora, '') AS franja,
            P.id_profesor,
            COALESCE(CONCAT(P.nombre, ' ', P.apellido), '') AS profesor
        FROM restriccion R
        JOIN franja F ON R.id_franja = F.id_franja
        JOIN profesor P ON R.id_profesor = P.id_profesor
        ORDER BY profesor,
                 FIELD(R.dia_semana, 'Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo'),
                 F.id_franja
    """)
    data = cur.fetchall()
    cur.close()
    return data

def obtenerPorId(id):
    cur = mysql.connection.cursor(DictCursor)
    cur.execute('SELECT * FROM restriccion WHERE id_restriccion = %s', (id,))
    data = cur.fetchone()
    cur.close()
    return data

def obtenerPorProfesorYPeriodo(id_profesor, periodo):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM restriccion WHERE id_profesor = %s AND periodo = %s', (id_profesor, periodo))
    data = cur.fetchall()
    cur.close()
    return data

def obtenerPeriodosUnicos():
    cur = mysql.connection.cursor()
    cur.execute("SELECT DISTINCT periodo FROM restriccion ORDER BY periodo DESC")
    data = cur.fetchall()
    cur.close()
    return data

def obtenerPorPeriodo(periodo):
    cur = mysql.connection.cursor(DictCursor)  # Cambiado a DictCursor
    cur.execute("""
        SELECT
            R.id_restriccion,
            COALESCE(R.periodo, '') AS periodo,
            COALESCE(R.dia_semana, '') AS dia_semana,
            F.id_franja,
            COALESCE(F.hora, '') AS franja,
            P.id_profesor,
            COALESCE(CONCAT(P.nombre, ' ', P.apellido), '') AS profesor
        FROM restriccion R
        JOIN franja F ON R.id_franja = F.id_franja
        JOIN profesor P ON R.id_profesor = P.id_profesor
        WHERE R.periodo = %s
        ORDER BY profesor,
                 FIELD(R.dia_semana, 'Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo'),
                 F.id_franja
    """, (periodo,))
    data = cur.fetchall()
    cur.close()
    return data

def guardar(periodo, dia_semana, franja, profesor):  # Agregado dia_semana
    cur = mysql.connection.cursor()
    cur.execute(
        'INSERT INTO restriccion (periodo, dia_semana, id_franja, id_profesor) VALUES (%s, %s, %s, %s)',
        (periodo, dia_semana, franja, profesor)
    )
    mysql.connection.commit()
    cur.close()

def editar(id, periodo, dia_semana, franja, profesor):  # Agregado dia_semana
    cur = mysql.connection.cursor()
    cur.execute(
        'UPDATE restriccion SET periodo = %s, dia_semana = %s, id_franja = %s, id_profesor = %s WHERE id_restriccion = %s',
        (periodo, dia_semana, franja, profesor, id)
    )
    mysql.connection.commit()
    cur.close()

def eliminar(id):
    cur = mysql.connection.cursor()
    cur.execute(
        'DELETE FROM restriccion WHERE id_restriccion = %s', (id,)
    )
    mysql.connection.commit()
    cur.close()