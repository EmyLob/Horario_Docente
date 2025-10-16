from flask import Blueprint, render_template, request, redirect, url_for
from utils.authMiddleware import login_required
from models import estado as estado_model

estado = Blueprint('estado', __name__)

@estado.route('/')
@login_required
def index():
    estados = estado_model.obtenerTodos()
    return render_template('estado/indexEstado.html', estados=estados)

@estado.route('/save', methods=['POST'])
@login_required
def guardar():
    id_estado = request.form['id_estado']
    nombre_estado = request.form['nombre_estado']
    
    estado_model.guardar(id_estado, nombre_estado)
    return redirect(url_for('estado.index'))

@estado.route('/edit/<id>')
@login_required
def editar(id):
    estado = estado_model.obtenerPorId(id)
    estados = estado_model.obtenerTodos()  # Obtener todos los estados
    return render_template('estado/editEstado.html', estado=estado[0], estados=estados)

@estado.route('/update/<id>', methods=['POST'])
@login_required
def actualizar(id):
    nombre_estado = request.form['nombre_estado']
    
    estado_model.editar(id, nombre_estado)
    return redirect(url_for('estado.index'))

@estado.route('/delete/<id>')
@login_required
def eliminar(id):
    estado_model.eliminar(id)
    return redirect(url_for('estado.index'))