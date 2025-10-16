from db import mysql

def obtenerTodos():
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM programa ORDER BY id_programa')
    data = cur.fetchall()
    cur.close()
    return data

def obtenerPorId(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM programa WHERE id_programa = %s', (id,))
    data = cur.fetchall()
    cur.close()
    return data

def guardar(nombre_programa, modalidad):
    cur = mysql.connection.cursor()
    cur.execute(
        'INSERT INTO programa (nombre_programa, modalidad) VALUES (%s, %s)', 
        (nombre_programa, modalidad)
    )
    mysql.connection.commit()
    cur.close()

def editar(id, nombre_programa, modalidad):
    cur = mysql.connection.cursor()
    cur.execute(
        'UPDATE programa SET nombre_programa = %s, modalidad = %s WHERE id_programa = %s', 
        (nombre_programa, modalidad, id)
    )
    mysql.connection.commit()
    cur.close()

def eliminar(id):
    cur = mysql.connection.cursor()
    cur.execute(
        'DELETE FROM programa WHERE id_programa = %s', (id,)
    )
    mysql.connection.commit()
    cur.close()