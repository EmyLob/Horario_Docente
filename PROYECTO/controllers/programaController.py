from flask import Blueprint, render_template, request, redirect, url_for
from utils.authMiddleware import login_required
from models import programa as programa_model

programa = Blueprint('programa', __name__)

@programa.route('/')
@login_required
def index():
    programas = programa_model.obtenerTodos()
    return render_template('programa/indexPrograma.html', programas=programas)

@programa.route('/save', methods=['POST'])
@login_required
def guardar():
    nombre_programa = request.form['nombre_programa']
    modalidad = request.form['modalidad']
    
    programa_model.guardar(nombre_programa, modalidad)
    return redirect(url_for('programa.index'))

@programa.route('/edit/<id>')
@login_required
def editar(id):
    programa = programa_model.obtenerPorId(id)
    return render_template('programa/editPrograma.html', programa=programa[0])

@programa.route('/update/<id>', methods=['POST'])
@login_required
def actualizar(id):
    nombre_programa = request.form['nombre_programa']
    modalidad = request.form['modalidad']
    
    programa_model.editar(id, nombre_programa, modalidad)
    return redirect(url_for('programa.index'))

@programa.route('/delete/<id>')
@login_required
def eliminar(id):
    programa_model.eliminar(id)
    return redirect(url_for('programa.index'))