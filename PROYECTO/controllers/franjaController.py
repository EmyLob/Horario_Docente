from flask import Blueprint, render_template, request, redirect, url_for
from utils.authMiddleware import login_required
from models import franja as franja_model

franja = Blueprint('franja', __name__)

@franja.route('/')
@login_required
def index():
    franjas = franja_model.obtenerTodos()
    return render_template('franjas/indexFranja.html', franjas=franjas)

@franja.route('/save', methods=['POST'])
@login_required
def guardar():
    hora = request.form['hora']

    franja_model.guardar(hora)
    return redirect(url_for('franja.index'))

@franja.route('/edit/<id>')
@login_required
def editar(id):
    franja = franja_model.obtenerPorId(id)
    return render_template('franjas/editFranja.html', franja=franja[0])

@franja.route('/update/<id>', methods=['POST'])
@login_required
def actualizar(id):
    hora = request.form['hora']

    franja_model.editar(id, hora)
    return redirect(url_for('franja.index'))

@franja.route('/delete/<id>')
@login_required
def eliminar(id):

    franja_model.eliminar(id)
    return redirect(url_for('franja.index'))