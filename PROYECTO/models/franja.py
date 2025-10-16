from db import mysql

def obtenerTodos():
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM franja')
    data = cur.fetchall()
    cur.close()
    return data

def obtenerPorId(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM franja WHERE id_franja = %s', (id,))
    data = cur.fetchall()
    cur.close()
    return data

def guardar(hora):
    cur = mysql.connection.cursor()
    cur.execute(
        'INSERT INTO franja (hora) VALUES (%s)', (hora,)
        )
    mysql.connection.commit()
    cur.close()

def editar(id, hora):
    cur = mysql.connection.cursor()
    cur.execute(
        'UPDATE franja SET hora = %s WHERE id_franja = %s', (hora, id)
        )
    mysql.connection.commit()
    cur.close()

def eliminar(id):
    cur = mysql.connection.cursor()
    # 1. Obtener todos los horarios de la franja
    cur.execute('SELECT id_horario FROM horario WHERE id_franja = %s', (id,))
    horarios = cur.fetchall()
    
    # 2. Eliminar horario_profesor de cada horario
    for horario in horarios:
        # CORRECCIÓN: Acceso compatible con tuplas Y diccionarios
        id_horario = horario['id_horario'] if isinstance(horario, dict) else horario[0]
        cur.execute('DELETE FROM horario_profesor WHERE id_horario = %s', (id_horario,))
    
    # 3. Eliminar horarios de la franja
    cur.execute('DELETE FROM horario WHERE id_franja = %s', (id,))
    
    # 4. Eliminar restricciones de la franja
    cur.execute('DELETE FROM restriccion WHERE id_franja = %s', (id,))
    
    # 5. Eliminar la franja
    cur.execute('DELETE FROM franja WHERE id_franja = %s', (id,))
    mysql.connection.commit()
    cur.close()