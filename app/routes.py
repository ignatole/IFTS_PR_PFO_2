from flask import Blueprint, request, jsonify, render_template
from .auth_service import registrar_usuario, validar_credenciales
from functools import wraps

bp = Blueprint('routes', __name__)

def basic_auth_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.authorization
        if not auth or not auth.username or not auth.password:
            return jsonify({'error': 'Autenticación requerida. Envíe credenciales en formato Basic Auth.'}), 401
        
        # Validar las credenciales utilizando la Capa de Servicio
        user = validar_credenciales(auth.username, auth.password)
        if not user:
            return jsonify({'error': 'Credenciales inválidas.'}), 403
        
        return f(user, *args, **kwargs)
    return decorated

@bp.route('/registro', methods=['POST'])
def registro():
    data = request.get_json()
    if not data or 'usuario' not in data or 'contraseña' not in data:
        return jsonify({'error': 'Faltan datos de usuario o contraseña'}), 400
        
    try:
        user = registrar_usuario(data['usuario'], data['contraseña'])
        return jsonify({'mensaje': 'Usuario registrado exitosamente'}), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or 'usuario' not in data or 'contraseña' not in data:
        return jsonify({'error': 'Faltan datos de usuario o contraseña'}), 400
        
    user = validar_credenciales(data['usuario'], data['contraseña'])
    if user:
        return jsonify({'mensaje': 'Login exitoso'})
        
    return jsonify({'error': 'Credenciales inválidas'}), 401

@bp.route('/tareas', methods=['GET'])
@basic_auth_required
def tareas(current_user):
    return render_template('tareas.html', username=current_user.username, tareas=current_user.tareas)
