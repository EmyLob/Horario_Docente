from flask import Blueprint, render_template, request, redirect, url_for, flash
from utils.authMiddleware import login_required
from models import profesor as profesor_model
from models import estado as estado_model
import MySQLdb
import re

profesor = Blueprint('profesor', __name__)

def validar_datos_profesor(nombre, apellido, telefono, correo):
    """
    Valida los datos del profesor según los criterios especificados
    Retorna (es_valido, lista_errores)
    """
    errores = []
    
    # Validar nombre (solo caracteres, espacios y acentos)
    if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚüÜñÑ\s]+$', nombre.strip()):
        errores.append('El nombre solo debe contener letras y espacios')
    
    if len(nombre.strip()) < 2:
        errores.append('El nombre debe tener al menos 2 caracteres')
    
    # Validar apellido (solo caracteres, espacios y acentos)
    if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚüÜñÑ\s]+$', apellido.strip()):
        errores.append('El apellido solo debe contener letras y espacios')
    
    if len(apellido.strip()) < 2:
        errores.append('El apellido debe tener al menos 2 caracteres')
    
    # Validar teléfono (exactamente 10 dígitos numéricos)
    telefono_limpio = telefono.strip()
    if not telefono_limpio:
        errores.append('El teléfono es obligatorio')
    elif not telefono_limpio.isdigit():
        errores.append('El teléfono solo debe contener números (sin espacios, guiones o paréntesis)')
    elif len(telefono_limpio) != 10:
        errores.append(f'El teléfono debe contener exactamente 10 números. Ingresaste {len(telefono_limpio)} números')
    
    # Validar correo electrónico
    patron_correo = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.(co|com|edu)$'
    if not re.match(patron_correo, correo.strip().lower()):
        errores.append('El correo debe ser válido y terminar en .co, .com o .edu')
    
    return len(errores) == 0, errores

@profesor.route('/')
@login_required
def index():
    profesores = profesor_model.obtenerTodos()
    estados = estado_model.obtenerTodos()
    return render_template('profesores/indexProfesor.html', profesores=profesores, estados=estados)

@profesor.route('/save', methods=['POST'])
@login_required
def guardar():
    nombre = request.form['nombre'].strip()
    apellido = request.form['apellido'].strip()
    telefono = request.form['telefono'].strip()
    correo = request.form['correo'].strip()
    direccion = request.form['direccion'].strip()
    idEstado = request.form['idEstado']
    
    # Validar campos vacíos
    if not all([nombre, apellido, telefono, correo, direccion, idEstado]):
        flash('Todos los campos son obligatorios', 'error')
        return redirect(url_for('profesor.index'))
    
    # Validar datos
    es_valido, errores = validar_datos_profesor(nombre, apellido, telefono, correo)
    
    if not es_valido:
        for error in errores:
            flash(error, 'error')
        return redirect(url_for('profesor.index'))
    
    try:
        profesor_model.guardar(nombre, apellido, telefono, correo, direccion, idEstado)
        flash('Profesor guardado exitosamente', 'success')
    except Exception as e:
        flash('Error al guardar el profesor', 'error')
    
    return redirect(url_for('profesor.index'))

@profesor.route('/edit/<id>')
@login_required
def editar(id):
    profesor = profesor_model.obtenerPorId(id)
    estados = estado_model.obtenerTodos()
    return render_template('profesores/editProfesor.html', profesor=profesor[0], estados=estados)

@profesor.route('/update/<id>', methods=['POST'])
@login_required
def actualizar(id):
    nombre = request.form['nombre'].strip()
    apellido = request.form['apellido'].strip()
    telefono = request.form['telefono'].strip()
    correo = request.form['correo'].strip()
    direccion = request.form['direccion'].strip()
    idEstado = request.form['idEstado']
    
    # Validar campos vacíos
    if not all([nombre, apellido, telefono, correo, direccion, idEstado]):
        flash('Todos los campos son obligatorios', 'error')
        return redirect(url_for('profesor.editar', id=id))
    
    # Validar datos
    es_valido, errores = validar_datos_profesor(nombre, apellido, telefono, correo)
    
    if not es_valido:
        for error in errores:
            flash(error, 'error')
        return redirect(url_for('profesor.editar', id=id))
    
    try:
        profesor_model.editar(id, nombre, apellido, telefono, correo, direccion, idEstado)
        flash('Profesor actualizado exitosamente', 'success')
    except Exception as e:
        flash('Error al actualizar el profesor', 'error')
        return redirect(url_for('profesor.editar', id=id))
    
    return redirect(url_for('profesor.index'))

@profesor.route('/delete/<id>')
@login_required
def eliminar(id):
    try:
        if profesor_model.tieneRestricciones(id):
            flash('No se puede eliminar el profesor porque tiene restricciones asociadas. Primero elimine las restricciones relacionadas.', 'error')
        else:
            profesor_model.eliminar(id)
            flash('Profesor eliminado exitosamente', 'success')
    except MySQLdb.IntegrityError as e:
        if e.args[0] == 1451:
            flash('No se puede eliminar el profesor porque está siendo utilizado en otras tablas del sistema.', 'error')
        else:
            flash('Error al eliminar el profesor', 'error')
    except Exception as e:
        flash('Error inesperado al eliminar el profesor', 'error')
    
    return redirect(url_for('profesor.index'))