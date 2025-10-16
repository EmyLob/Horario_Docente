from db import mysql

def obtenerTodos():
    cur = mysql.connection.cursor()
    cur.execute('SELECT H.id_horario id_horario, H.dia_semana dia_semana, H.id_franja id_franja, F.hora hora FROM horario H JOIN franja F ON H.id_franja = F.id_franja')
    data = cur.fetchall()
    cur.close()
    return data

def obtenerPorId(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM horario WHERE id_horario = %s', (id,))
    data = cur.fetchall()
    cur.close()
    return data

def guardar(dia_semana, id_franja):
    cur = mysql.connection.cursor()
    cur.execute(
        'INSERT INTO horario (dia_semana, id_franja) VALUES (%s, %s)', (dia_semana, id_franja)
        )
    mysql.connection.commit()
    cur.close()

def editar(id, dia_semana, id_franja):
    cur = mysql.connection.cursor()
    cur.execute(
        'UPDATE horario SET dia_semana = %s, id_franja = %s WHERE id_horario = %s', (dia_semana, id_franja, id)
        )
    mysql.connection.commit()
    cur.close()

def eliminar(id):
    cur = mysql.connection.cursor()
    # 1. Eliminar asignaciones del horario
    cur.execute('DELETE FROM horario_profesor WHERE id_horario = %s', (id,))
    # 2. Eliminar el horario
    cur.execute('DELETE FROM horario WHERE id_horario = %s', (id,))
    mysql.connection.commit()
    cur.close()