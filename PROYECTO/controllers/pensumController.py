from flask import Blueprint, render_template, request, redirect, url_for, flash
from utils.authMiddleware import login_required
from models import pensum as pensum_model
from models import estado as estado_model
from models import programa as programa_model

pensum = Blueprint('pensum', __name__)

@pensum.route('/')
@login_required
def index():
    pensums = pensum_model.obtenerTodos()
    estados = estado_model.obtenerTodos()
    programas = programa_model.obtenerTodos()
    return render_template('pensums/indexPensum.html', 
                         pensums=pensums, 
                         estados=estados, 
                         programas=programas)

@pensum.route('/save', methods=['POST'])
@login_required
def guardar():
    id_programa = request.form['id_programa']
    creditos = request.form['creditos']
    id_estado = request.form['idEstado']
    
    try:
        creditos = int(creditos)  # Convert to integer
        if creditos <= 0:
            flash('Los créditos deben ser mayores a 0', 'error')
            return redirect(url_for('pensum.index'))
        if creditos > 360:
            flash('Los créditos no pueden superar los 360', 'error')
            return redirect(url_for('pensum.index'))
        
        pensum_model.guardar(id_programa, creditos, id_estado)
        flash('Pénsum guardado exitosamente', 'success')
    except ValueError:
        flash('Los créditos deben ser un número válido', 'error')
    
    return redirect(url_for('pensum.index'))

@pensum.route('/edit/<id>')
@login_required
def editar(id):
    pensum = pensum_model.obtenerPorId(id)
    estados = estado_model.obtenerTodos()
    programas = programa_model.obtenerTodos()
    return render_template('pensums/editPensum.html', 
                         pensum=pensum[0], 
                         estados=estados, 
                         programas=programas)

@pensum.route('/update/<id>', methods=['POST'])
@login_required
def actualizar(id):
    id_programa = request.form['id_programa']
    creditos = request.form['creditos']
    id_estado = request.form['idEstado']
    
    try:
        creditos = int(creditos)  # Convert to integer
        if creditos <= 0:
            flash('Los créditos deben ser mayores a 0', 'error')
            return redirect(url_for('pensum.index'))
        if creditos > 360:
            flash('Los créditos no pueden superar los 360', 'error')
            return redirect(url_for('pensum.index'))
        
        pensum_model.editar(id, id_programa, creditos, id_estado)
        flash('Pénsum actualizado exitosamente', 'success')
    except ValueError:
        flash('Los créditos deben ser un número válido', 'error')
    
    return redirect(url_for('pensum.index'))

@pensum.route('/delete/<id>')
@login_required
def eliminar(id):
    try:
        # Verificar si tiene cursos asociados
        if pensum_model.tieneCursosAsociados(id):
            # En lugar de eliminar, desactivar el pénsum
            pensum_model.desactivar(id)
            flash('Pénsum desactivado porque tiene cursos asociados', 'warning')
        else:
            # Si no tiene cursos, eliminar normalmente
            pensum_model.eliminar(id)
            flash('Pénsum eliminado exitosamente', 'success')
    except Exception as e:
        flash('Error al procesar la solicitud', 'error')
    
    return redirect(url_for('pensum.index'))