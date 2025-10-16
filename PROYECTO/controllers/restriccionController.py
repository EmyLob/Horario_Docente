from flask import Blueprint, render_template, request, redirect, url_for
from utils.authMiddleware import login_required
from models import restriccion as restriccion_model, franja as franja_model, profesor as profesor_model

restriccion = Blueprint('restriccion', __name__)

@restriccion.route('/')
@login_required
def index():
    periodo_seleccionado = request.args.get('periodo', '')
    
    if periodo_seleccionado and periodo_seleccionado != '':
        restricciones = restriccion_model.obtenerPorPeriodo(periodo_seleccionado)
    else:
        restricciones = restriccion_model.obtenerTodos()
    
    # Lista de días de la semana
    dias_semana = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
    
    franjas = franja_model.obtenerTodos()
    profesores = profesor_model.obtenerTodosActivos()
    periodos = restriccion_model.obtenerPeriodosUnicos()
    
    return render_template('restricciones/indexRestriccion.html', 
                         restricciones=restricciones, 
                         franjas=franjas, 
                         profesores=profesores,
                         periodos=periodos,
                         dias_semana=dias_semana,
                         periodo_seleccionado=periodo_seleccionado)

@restriccion.route('/save', methods=['POST'])
@login_required
def guardar():
    periodo = request.form['periodo']
    dia_semana = request.form['dia_semana']  # AGREGADO
    franja = request.form['franja']
    profesor = request.form['profesor']
    restriccion_model.guardar(periodo, dia_semana, franja, profesor)  # AGREGADO dia_semana
    return redirect(url_for('restriccion.index'))

@restriccion.route('/edit/<id>')
@login_required
def editar(id):
    restriccion_data = restriccion_model.obtenerPorId(id)
    
    if not restriccion_data:
        return redirect(url_for('restriccion.index'))
    
    # Lista de días de la semana
    dias_semana = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
    
    franjas = franja_model.obtenerTodos()
    profesores = profesor_model.obtenerTodosActivos()
    
    return render_template('restricciones/editRestriccion.html', 
                         restriccion=restriccion_data,  # Ya no necesita [0] porque fetchone() devuelve un solo registro
                         franjas=franjas, 
                         profesores=profesores,
                         dias_semana=dias_semana)

@restriccion.route('/update/<id>', methods=['POST'])
@login_required
def actualizar(id):
    periodo = request.form['periodo']
    dia_semana = request.form['dia_semana']  # AGREGADO
    franja = request.form['franja']
    profesor = request.form['profesor']
    restriccion_model.editar(id, periodo, dia_semana, franja, profesor)  # AGREGADO dia_semana
    return redirect(url_for('restriccion.index'))

@restriccion.route('/delete/<id>')
@login_required
def eliminar(id):
    restriccion_model.eliminar(id)
    return redirect(url_for('restriccion.index'))