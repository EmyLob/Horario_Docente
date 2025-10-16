from flask import Flask, redirect, url_for, session
from datetime import timedelta
from db import mysql

# Controladores
from controllers.authController import auth
from controllers.cursoController import curso
from controllers.franjaController import franja
from controllers.horarioProfesorController import horario_profesor
from controllers.horarioController import horario
from controllers.pensumController import pensum
from controllers.profesorController import profesor
from controllers.restriccionController import restriccion
from controllers.programaController import programa
from controllers.estadoController import estado

app = Flask(__name__)
app.secret_key = "bc41795229d2f681455effc324a4e6b85a8bd9315c82758f4023319604e8b734"

# Conexión a BD
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'proyecto1'
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

mysql.init_app(app)

# Configuración del tiempo de la sesión
app.permanent_session_lifetime = timedelta(hours=2)

# Registro de controladores
app.register_blueprint(auth)
app.register_blueprint(curso, url_prefix='/cursos')
app.register_blueprint(franja, url_prefix='/franjas')
app.register_blueprint(horario_profesor, url_prefix='/horarios_profesores')
app.register_blueprint(horario, url_prefix='/horarios')
app.register_blueprint(pensum, url_prefix='/pensums')
app.register_blueprint(profesor, url_prefix='/profesor')
app.register_blueprint(restriccion, url_prefix='/restricciones')
app.register_blueprint(programa, url_prefix='/programa')
app.register_blueprint(estado, url_prefix='/estado')

@app.route('/')
def index():
    # ✅ CORREGIDO: La lógica estaba invertida
    if 'user_credentials' in session:
        # Si está logueado, ir al dashboard de profesores
        return redirect(url_for('profesor.index'))
    else:
        # Si NO está logueado, ir al login
        return redirect(url_for('auth.login'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)