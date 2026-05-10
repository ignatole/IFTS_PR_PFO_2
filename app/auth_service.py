from .models import User
from .database import db

def registrar_usuario(nombre, password):
    if not nombre or not nombre.strip():
        raise ValueError("El nombre de usuario no puede estar vacío.")
    if not password:
        raise ValueError("La contraseña no puede estar vacía.")
        
    if User.query.filter_by(username=nombre).first():
        raise ValueError("El nombre de usuario ya está en uso.")
        
    user = User(username=nombre)
    user.set_password(password) # Usando el método del modelo para no exponerla en texto plano
    
    db.session.add(user)
    db.session.commit()
    
    return user

def validar_credenciales(nombre, password):
    if not nombre or not password:
        return None
        
    user = User.query.filter_by(username=nombre).first()
    
    # Compara los hashes usando el método del modelo
    if user and user.check_password(password):
        return user
        
    return None
