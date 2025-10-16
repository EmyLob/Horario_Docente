from db import mysql

def obtenerTodos():
    cur = mysql.connection.cursor()
    cur.execute("SELECT HP.id_Horarioprofe id, HP.id_profesor id_profesor, HP.periodo periodo FROM horario_profesor HP")
    data = cur.fetchall()
    cur.close()
    return data

def obtenerHorarioProfesorYPeriodo(id_profesor, periodo):
    cur = mysql.connection.cursor()
    cur.execute("SELECT HP.id_Horarioprofe id, HP.grupo grupo, HP.periodo periodo, CONCAT(P.nombre, ' ', P.apellido) profesor, C.nombre_curso curso, H.dia_semana dia, F.hora franja FROM horario_profesor HP JOIN horario H ON HP.id_horario = H.id_horario JOIN franja F ON H.id_franja = F.id_franja JOIN curso C ON HP.id_curso = C.id_curso JOIN profesor P ON HP.id_profesor = P.id_profesor WHERE HP.id_profesor = %s AND HP.periodo = %s", (id_profesor, periodo))
    data = cur.fetchall()
    cur.close()
    return data

def obtenerPorId(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM horario_profesor WHERE id_Horarioprofe = %s', (id,))
    data = cur.fetchall()
    cur.close()
    return data

def existeCruceHorario(id_profesor, id_horario):
    cur = mysql.connection.cursor()
    cur.execute('SELECT H.id_Horarioprofe FROM horario_profesor H WHERE H.id_profesor = %s AND H.id_horario = %s', (id_profesor, id_horario))
    data = cur.fetchall()
    cur.close()

    return True if data else False

def guardar(profesor, curso, horario, grupo, periodo):
    cur = mysql.connection.cursor()
    cur.execute(
        'INSERT INTO horario_profesor (id_profesor, id_curso, id_horario, grupo, periodo) VALUES (%s, %s, %s, %s, %s)', (profesor, curso, horario, grupo, periodo)
        )
    mysql.connection.commit()
    cur.close()

def editar(id, profesor, curso, horario, grupo, periodo):
    cur = mysql.connection.cursor()
    cur.execute(
        'UPDATE horario_profesor SET id_profesor = %s, id_curso = %s, id_horario = %s, grupo = %s, periodo = %s WHERE id_Horarioprofe = %s', (profesor, curso, horario, grupo, periodo, id)
        )
    mysql.connection.commit()
    cur.close()

def eliminar(id):
    cur = mysql.connection.cursor()
    cur.execute(
        'DELETE FROM horario_profesor WHERE id_Horarioprofe = %s', (id,)
        )
    mysql.connection.commit()
    cur.close()