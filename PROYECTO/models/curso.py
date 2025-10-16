from db import mysql

def obtenerTodos():
    cur = mysql.connection.cursor()
    cur.execute('''
        SELECT C.id_curso id_curso, C.nombre_curso nombre_curso, 
               C.creditos creditos, C.semestre semestre, 
               PR.nombre_programa Programa, C.h_teoricas h_teoricas, 
               C.h_practicas h_practicas 
        FROM curso C 
        JOIN pensum P ON C.id_pensum = P.id_pensum 
        JOIN programa PR ON P.id_programa = PR.id_programa 
        ORDER BY CAST(semestre AS UNSIGNED)
    ''')
    cursos = cur.fetchall()
    cur.close()
    return cursos

def obtenerPorId(id):
    cur = mysql.connection.cursor()
    cur.execute('''
        SELECT id_curso, nombre_curso, id_pensum, creditos, 
               h_teoricas, h_practicas, semestre 
        FROM curso 
        WHERE id_curso = %s
    ''', (id,))
    data = cur.fetchall()
    cur.close()
    return data

def guardar(nombre_curso, id_pensum, creditos, h_teoricas, h_practicas, semestre):
    cur = mysql.connection.cursor()
    try:
        cur.execute('''
            INSERT INTO curso (nombre_curso, id_pensum, creditos, 
                             h_teoricas, h_practicas, semestre) 
            VALUES (%s, %s, %s, %s, %s, %s)
        ''', (nombre_curso, id_pensum, creditos, h_teoricas, h_practicas, semestre))
        mysql.connection.commit()
        return True, "Curso guardado exitosamente"
    except Exception as e:
        mysql.connection.rollback()
        return False, f"Error al guardar curso: {str(e)}"
    finally:
        cur.close()

def editar(id, nombre_curso, id_pensum, creditos, h_teoricas, h_practicas, semestre):
    cur = mysql.connection.cursor()
    try:
        cur.execute('''
            UPDATE curso 
            SET nombre_curso = %s, id_pensum = %s, creditos = %s, 
                h_teoricas = %s, h_practicas = %s, semestre = %s 
            WHERE id_curso = %s
        ''', (nombre_curso, id_pensum, creditos, h_teoricas, h_practicas, semestre, id))
        mysql.connection.commit()
        return True, "Curso actualizado exitosamente"
    except Exception as e:
        mysql.connection.rollback()
        return False, f"Error al actualizar curso: {str(e)}"
    finally:
        cur.close()

def tieneRestricciones(id_curso):
    """Verifica si el curso tiene horarios asignados en horario_profesor."""
    cur = mysql.connection.cursor()
    try:
        cur.execute('SELECT COUNT(*) FROM horario_profesor WHERE id_curso = %s', (id_curso,))
        result = cur.fetchone()
        count = result[0] if isinstance(result, tuple) else result['COUNT(*)']
        return count > 0
    finally:
        cur.close()

def obtenerHorariosRelacionados(id_curso):
    """Obtiene información detallada de los horarios asociados al curso."""
    cur = mysql.connection.cursor()
    try:
        cur.execute('''
            SELECT hp.grupo, hp.periodo, 
                   CONCAT(p.nombre, ' ', p.apellido) as profesor
            FROM horario_profesor hp
            JOIN profesor p ON hp.id_profesor = p.id_profesor
            WHERE hp.id_curso = %s
            GROUP BY hp.grupo, hp.periodo, p.id_profesor
        ''', (id_curso,))
        horarios = cur.fetchall()
        return horarios
    finally:
        cur.close()

def eliminar(id):
    """
    Elimina un curso y todos sus horarios relacionados.
    Retorna: (éxito: bool, mensaje: str, cantidad_eliminada: int)
    """
    cur = mysql.connection.cursor()
    try:
        # Verificar cuántos horarios hay relacionados
        cur.execute('SELECT COUNT(*) FROM horario_profesor WHERE id_curso = %s', (id,))
        result = cur.fetchone()
        total_horarios = result[0] if isinstance(result, tuple) else result['COUNT(*)']
        
        print(f"[INFO] Curso ID {id}: Se encontraron {total_horarios} horarios relacionados")
        
        # Eliminar primero los horarios relacionados (respetando FK)
        if total_horarios > 0:
            cur.execute('DELETE FROM horario_profesor WHERE id_curso = %s', (id,))
            print(f"[INFO] Eliminados {cur.rowcount} registros de horario_profesor")
        
        # Ahora eliminar el curso
        cur.execute('DELETE FROM curso WHERE id_curso = %s', (id,))
        
        if cur.rowcount == 0:
            mysql.connection.rollback()
            return False, "El curso no existe o ya fue eliminado", 0
        
        # Confirmar transacción
        mysql.connection.commit()
        
        mensaje = f"Curso eliminado exitosamente"
        if total_horarios > 0:
            mensaje += f" (junto con {total_horarios} horarios asociados)"
        
        return True, mensaje, total_horarios
        
    except Exception as e:
        mysql.connection.rollback()
        error_msg = str(e)
        print(f"[ERROR] Al eliminar curso {id}: {error_msg}")
        
        # Mensaje más amigable según el tipo de error
        if "foreign key constraint" in error_msg.lower():
            return False, "No se puede eliminar: el curso tiene dependencias en otras tablas", 0
        else:
            return False, f"Error al eliminar curso: {error_msg}", 0
            
    finally:
        cur.close()

def eliminarConValidacion(id):
    """
    Versión alternativa que previene eliminación si hay restricciones.
    Útil si prefieres avisar al usuario antes de eliminar.
    """
    if tieneRestricciones(id):
        horarios = obtenerHorariosRelacionados(id)
        return False, "El curso tiene horarios asignados. Elimínelos primero.", horarios
    
    return eliminar(id)