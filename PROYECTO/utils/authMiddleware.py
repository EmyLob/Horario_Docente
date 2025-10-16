from functools import wraps
from flask import session, redirect, url_for, flash

def login_required(f):
    """Decorador para proteger rutas que requieren autenticación."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_credentials' not in session:
            flash('Debe iniciar sesión para acceder a esta página', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """Decorador para rutas que requieren permisos de administrador."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_credentials' not in session:
            flash('Debe iniciar sesión', 'warning')
            return redirect(url_for('auth.login'))
        
        # Aquí puedes agregar lógica adicional para verificar roles
        # Por ejemplo: if session['user_credentials'].get('rol') != 'admin':
        
        return f(*args, **kwargs)
    return decorated_function