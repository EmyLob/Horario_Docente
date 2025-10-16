# models/estado.py
from db import mysql

def obtenerTodos():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM estado")
    data = cursor.fetchall()
    cursor.close()
    return data

def obtenerPorId(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM estado WHERE id_estado = %s', (id,))
    data = cur.fetchall()
    cur.close()
    return data

def obtenerPorNombre(nombre_estado):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM estado WHERE nombre_estado = %s', (nombre_estado,))
    data = cur.fetchall()
    cur.close()
    return data

def guardar(id_estado, nombre_estado):
    cur = mysql.connection.cursor()
    cur.execute(
        'INSERT INTO estado (id_estado, nombre_estado) VALUES (%s, %s)', 
        (id_estado, nombre_estado)
    )
    mysql.connection.commit()
    cur.close()

def editar(id, nombre_estado):
    cur = mysql.connection.cursor()
    cur.execute(
        'UPDATE estado SET nombre_estado = %s WHERE id_estado = %s', 
        (nombre_estado, id)
    )
    mysql.connection.commit()
    cur.close()

def eliminar(id):
    cur = mysql.connection.cursor()
    cur.execute(
        'DELETE FROM estado WHERE id_estado = %s', (id,)
    )
    mysql.connection.commit()
    cur.close()

def existeId(id_estado):
    cur = mysql.connection.cursor()
    cur.execute('SELECT COUNT(*) FROM estado WHERE id_estado = %s', (id_estado,))
    count = cur.fetchone()[0]
    cur.close()
    return count > 0

def existeNombre(nombre_estado, id_excluir=None):
    cur = mysql.connection.cursor()
    if id_excluir:
        cur.execute(
            'SELECT COUNT(*) FROM estado WHERE nombre_estado = %s AND id_estado != %s', 
            (nombre_estado, id_excluir)
        )
    else:
        cur.execute('SELECT COUNT(*) FROM estado WHERE nombre_estado = %s', (nombre_estado,))
    count = cur.fetchone()[0]
    cur.close()
    return count > 0