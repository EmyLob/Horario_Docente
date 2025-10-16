from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from utils.authMiddleware import login_required
from models import horario as horario_model, horarios_profesores as horario_profesor_model, profesor as profesor_model, curso as curso_model, franja as franjas_model, restriccion as restriccion_model

horario_profesor = Blueprint('horarios_profesores', __name__)

@horario_profesor.route('/')
@login_required
def index():
    # Intentar obtener filtros de la sesión o de los parámetros GET
    query = session.pop('profesor_seleccionado', None)
    
    # Si hay parámetros en la URL, usarlos (esto mantiene los filtros después de guardar)
    profesor_filtro = request.args.get('profesor', '')
    periodo_filtro = request.args.get('periodo', '')
    
    if profesor_filtro and periodo_filtro:
        query = {'profesor': profesor_filtro, 'periodo': periodo_filtro}

    profesores = profesor_model.obtenerTodosActivos()
    cursos = curso_model.obtenerTodos()
    horarios = horario_model.obtenerTodos()
    restricciones = restriccion_model.obtenerTodos()
    horarios_profesores_completo = horario_profesor_model.obtenerTodos()
    
    # Agregar horario_seleccionado como None por defecto
    horario_seleccionado = None

    if query:
        horario_profesores = horario_profesor_model.obtenerHorarioProfesorYPeriodo(query['profesor'], query['periodo'])
        franjas = franjas_model.obtenerTodos()

        if not horario_profesores: 
            flash('El profesor seleccionado no cuenta con horario para el periodo estipulado', 'info')
        
        return render_template('horarios_profesores/indexHorarioProf.html', 
                             horario_profesores=horario_profesores, 
                             franjas=franjas, 
                             profesores=profesores, 
                             cursos=cursos, 
                             horarios=horarios, 
                             restricciones=restricciones, 
                             horarios_profesores_completo=horarios_profesores_completo,
                             horario_seleccionado=horario_seleccionado,
                             profesor_filtrado=query['profesor'],
                             periodo_filtrado=query['periodo'])

    return render_template('horarios_profesores/indexHorarioProf.html', 
                         profesores=profesores, 
                         cursos=cursos, 
                         horarios=horarios, 
                         restricciones=restricciones, 
                         horarios_profesores_completo=horarios_profesores_completo,
                         horario_seleccionado=horario_seleccionado,
                         profesor_filtrado='',
                         periodo_filtrado='')

@horario_profesor.route('/profesor', methods=['POST'])
@login_required
def buscar():
    profesor = request.form['profesor_filtro']
    periodo = request.form['periodo_filtro']
    
    # Redirigir con parámetros en la URL en lugar de sesión
    return redirect(url_for('horarios_profesores.index', profesor=profesor, periodo=periodo))

@horario_profesor.route('/save', methods=['POST'])
@login_required
def guardar():
    profesor = request.form['profesor']
    curso = request.form['curso']
    horario = request.form['horario']
    grupo = request.form['grupo']
    periodo = request.form['periodo']

    if _verificarHorario(profesor, periodo, horario):
        # Si hay error, mantener los filtros
        return redirect(url_for('horarios_profesores.index', profesor=profesor, periodo=periodo))

    horario_profesor_model.guardar(profesor, curso, horario, grupo, periodo)
    flash('Guardado con éxito', 'success')
    
    # Redirigir manteniendo los filtros en la URL
    return redirect(url_for('horarios_profesores.index', profesor=profesor, periodo=periodo))

@horario_profesor.route('/edit/<id>')
@login_required
def editar(id):
    horario_profesor_data = horario_profesor_model.obtenerPorId(id)
    profesores = profesor_model.obtenerTodosActivos()
    cursos = curso_model.obtenerTodos()
    horarios = horario_model.obtenerTodos()
    restricciones = restriccion_model.obtenerTodos()
    
    # Pasar el horario seleccionado para edición
    horario_seleccionado = horario_profesor_data[0]['id_horario'] if horario_profesor_data else None
    
    return render_template('horarios_profesores/editHorarioProf.html', 
                         horario_profesor=horario_profesor_data[0], 
                         profesores=profesores, 
                         cursos=cursos, 
                         horarios=horarios, 
                         restricciones=restricciones,
                         horario_seleccionado=horario_seleccionado)

@horario_profesor.route('/update/<id>', methods=['POST'])
@login_required
def actualizar(id):
    profesor = request.form['profesor']
    curso = request.form['curso']
    horario = request.form['horario']
    grupo = request.form['grupo']
    periodo = request.form['periodo']

    if _verificarHorario(profesor, periodo, horario):
        return redirect(url_for('horarios_profesores.editar', id=id))

    horario_profesor_model.editar(id, profesor, curso, horario, grupo, periodo)
    flash('Actualizado con éxito', 'success')
    
    # Redirigir manteniendo los filtros en la URL
    return redirect(url_for('horarios_profesores.index', profesor=profesor, periodo=periodo))

@horario_profesor.route('/delete/<id>')
@login_required
def eliminar(id):
    # Obtener datos del horario antes de eliminar para mantener filtros
    horario_data = horario_profesor_model.obtenerPorId(id)
    profesor = horario_data[0]['id_profesor'] if horario_data else ''
    periodo = horario_data[0]['periodo'] if horario_data else ''
    
    horario_profesor_model.eliminar(id)
    flash('Eliminado con éxito', 'success')
    
    # Redirigir manteniendo los filtros en la URL
    return redirect(url_for('horarios_profesores.index', profesor=profesor, periodo=periodo))

def _verificarHorario(profesor, periodo, horario):
    restricciones_profesor = restriccion_model.obtenerPorProfesorYPeriodo(profesor, periodo)
    franja_actual = horario_model.obtenerPorId(horario)
    
    # COMENTAR ESTA LÍNEA PARA IGNORAR VALIDACIÓN DE CRUCE DE HORARIOS
    # existeCruceHorario = horario_profesor_model.existeCruceHorario(profesor, horario)

    # Se extraen todas las franjas restringidas
    franjas_restringidas = [r['id_franja'] if isinstance(r, dict) else r.id_franja for r in restricciones_profesor]

    # Validar solo restricciones de horario del profesor
    if franja_actual[0]['id_franja'] not in franjas_restringidas:
        flash('No se puede guardar el registro porque el docente no puede dar clases en ese horario.', 'danger')
        return True
    
    # COMENTAR ESTAS LÍNEAS PARA IGNORAR VALIDACIÓN DE CRUCE DE HORARIOS
    # if existeCruceHorario:
    #     flash('No se puede guardar el registro porque existe un cruce de horario.', 'danger')
    #     return True
    
    return False