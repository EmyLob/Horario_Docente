from flask import Blueprint, render_template, request, redirect, url_for
from utils.authMiddleware import login_required
from models import horario as horario_model, franja as franja_model

horario = Blueprint('horario', __name__)

@horario.route('/')
@login_required
def index():
    horarios = horario_model.obtenerTodos()
    franjas = franja_model.obtenerTodos()
    return render_template('horarios/indexHorario.html', horarios=horarios, franjas=franjas)

@horario.route('/save', methods=['POST'])
@login_required
def guardar():
    dia_semana = request.form['dia_semana']
    id_franja = request.form['id_franja']

    horario_model.guardar(dia_semana, id_franja)
    return redirect(url_for('horario.index'))

@horario.route('/edit/<id>')
@login_required
def editar(id):
    horario = horario_model.obtenerPorId(id)
    franjas = franja_model.obtenerTodos()
    return render_template('horarios/editHorario.html', horario=horario[0], franjas=franjas)

@horario.route('/update/<id>', methods=['POST'])
@login_required
def actualizar(id):
    dia_semana = request.form['dia_semana']
    id_franja = request.form['id_franja']

    horario_model.editar(id, dia_semana, id_franja)
    return redirect(url_for('horario.index'))

@horario.route('/delete/<id>')
@login_required
def eliminar(id):

    horario_model.eliminar(id)
    return redirect(url_for('horario.index'))