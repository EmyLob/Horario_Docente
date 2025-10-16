from flask import Blueprint, render_template, request, redirect, url_for, flash
from utils.authMiddleware import login_required
from models import curso as curso_model, pensum as pensum_model
import MySQLdb

curso = Blueprint('curso', __name__)

def validar_datos_curso(nombre, creditos, h_teoricas, h_practicas, semestre):
    """
    Valida los datos del curso.
    Retorna (es_valido, diccionario_errores)
    """
    errores = {}

    # Validar campos vacíos
    if not all([nombre, creditos, h_teoricas, h_practicas, semestre]):
        errores['campos_vacios'] = 'Todos los campos son obligatorios.'
        return False, errores

    # Validar nombre
    if len(nombre.strip()) < 3:
        errores['nombre_curso'] = 'El nombre del curso debe tener al menos 3 caracteres.'

    # Validar campos numéricos y que sean positivos
    try:
        creditos = int(creditos)
        h_teoricas = int(h_teoricas)
        h_practicas = int(h_practicas)
        semestre = int(semestre)
        
        if creditos <= 0:
            errores['creditos'] = 'Los créditos deben ser un número positivo mayor a 0.'
        elif creditos > 9:
            errores['creditos'] = 'Los créditos no pueden superar los 9.'
        
        if h_teoricas < 0:
            errores['h_teoricas'] = 'Las horas teóricas no pueden ser negativas.'
        
        if h_practicas < 0:
            errores['h_practicas'] = 'Las horas prácticas no pueden ser negativas.'
        
        if semestre <= 0:
            errores['semestre'] = 'El semestre debe ser un número positivo mayor a 0.'
        
        # Validar que la suma de horas no exceda 20
        if (h_teoricas + h_practicas) > 20:
            errores['horas_total'] = 'La suma de las horas teóricas y prácticas no puede exceder las 20 horas.'
            
    except (ValueError, TypeError):
        errores['numericos'] = 'Los créditos, horas y semestre deben ser números válidos.'

    return len(errores) == 0, errores

@curso.route('/')
@login_required
def index():
    cursos = curso_model.obtenerTodos()
    pensums = pensum_model.obtenerTodosActivos()
    return render_template('cursos/indexCurso.html', cursos=cursos, pensums=pensums, errors={}, form_data={})

@curso.route('/save', methods=['POST'])
@login_required
def guardar():
    nombre_curso = request.form['nombre_curso'].strip()
    id_pensum = request.form['id_pensum']
    creditos = request.form['creditos']
    h_teoricas = request.form['h_teoricas']
    h_practicas = request.form['h_practicas']
    semestre = request.form['semestre']
    
    es_valido, errores = validar_datos_curso(nombre_curso, creditos, h_teoricas, h_practicas, semestre)

    if not es_valido:
        # Si hay error de campos vacíos, mostrarlo como flash
        if 'campos_vacios' in errores:
            flash(errores['campos_vacios'], 'error')
        
        cursos = curso_model.obtenerTodos()
        pensums = pensum_model.obtenerTodosActivos()
        return render_template('cursos/indexCurso.html', 
                               cursos=cursos, 
                               pensums=pensums, 
                               errors=errores, 
                               form_data=request.form)
    try:
        curso_model.guardar(nombre_curso, id_pensum, creditos, h_teoricas, h_practicas, semestre)
        flash('Curso guardado exitosamente', 'success')
    except Exception as e:
        flash(f'Error al guardar el curso: {e}', 'error')

    return redirect(url_for('curso.index'))

@curso.route('/edit/<id>')
@login_required
def editar(id):
    try:
        curso_data = curso_model.obtenerPorId(id)
        if not curso_data:
            flash('Curso no encontrado.', 'error')
            return redirect(url_for('curso.index'))
        pensums = pensum_model.obtenerTodosActivos()
        return render_template('cursos/editCurso.html', curso=curso_data[0], pensums=pensums, errors={})
    except Exception as e:
        flash(f'Error al cargar el curso para edición: {e}', 'error')
        return redirect(url_for('curso.index'))

@curso.route('/update/<id>', methods=['POST'])
@login_required
def actualizar(id):
    nombre_curso = request.form['nombre_curso'].strip()
    id_pensum = request.form['id_pensum']
    creditos = request.form['creditos']
    h_teoricas = request.form['h_teoricas']
    h_practicas = request.form['h_practicas']
    semestre = request.form['semestre']

    es_valido, errores = validar_datos_curso(nombre_curso, creditos, h_teoricas, h_practicas, semestre)

    if not es_valido:
        # Si hay error de campos vacíos, mostrarlo como flash
        if 'campos_vacios' in errores:
            flash(errores['campos_vacios'], 'error')
                
        pensums = pensum_model.obtenerTodosActivos()
        curso_data = {
            'id_curso': id,
            'nombre_curso': request.form.get('nombre_curso'),
            'id_pensum': request.form.get('id_pensum'),
            'creditos': request.form.get('creditos'),
            'h_teoricas': request.form.get('h_teoricas'),
            'h_practicas': request.form.get('h_practicas'),
            'semestre': request.form.get('semestre')
        }
        return render_template('cursos/editCurso.html',
                               curso=curso_data,
                               pensums=pensums,
                               errors=errores)
    
    try:
        curso_model.editar(id, nombre_curso, id_pensum, creditos, h_teoricas, h_practicas, semestre)
        flash('Curso actualizado exitosamente', 'success')
    except Exception as e:
        flash(f'Error al actualizar el curso: {e}', 'error')
        return redirect(url_for('curso.editar', id=id))
    
    return redirect(url_for('curso.index'))

@curso.route('/delete/<id>')
@login_required
def eliminar(id):
    try:
        if curso_model.tieneRestricciones(id):
            flash('No se puede eliminar el curso porque tiene dependencias asociadas (ej. inscripciones o calificaciones).', 'error')
        else:
            curso_model.eliminar(id)
            flash('Curso eliminado exitosamente', 'success')
    except MySQLdb.IntegrityError as e:
        if e.args[0] == 1451:
            flash('No se puede eliminar el curso porque está siendo utilizado en otras tablas.', 'error')
        else:
            flash(f'Error de integridad al eliminar el curso: {e}', 'error')
    except MySQLdb.OperationalError as e:
        if e.args[0] == 1146:
            flash('Error al eliminar: Una tabla referenciada no existe en la base de datos. Contacta al administrador.', 'error')
        else:
            flash(f'Error de base de datos al eliminar el curso: {e}', 'error')
    except Exception as e:
        flash(f'Error inesperado al eliminar el curso: {e}', 'error')
    
    return redirect(url_for('curso.index'))