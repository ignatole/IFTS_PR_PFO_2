import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app
from app.database import db
from app.models import User, Tarea
import secrets
import string

def generate_random_string(length=8):
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for i in range(length))

def seed_database():
    with app.app_context():
        print("Borrando datos anteriores...")
        db.drop_all()
        
        print("Creando tablas...")
        db.create_all()

        print("Creando usuarios de prueba...")
        
        user1_name = f"user_{generate_random_string(5)}"
        user1_pass = generate_random_string(10)
        user1 = User(username=user1_name)
        user1.set_password(user1_pass)
        
        user2_name = f"admin_{generate_random_string(5)}"
        user2_pass = generate_random_string(12)
        user2 = User(username=user2_name)
        user2.set_password(user2_pass)
        
        db.session.add_all([user1, user2])
        db.session.commit()

        print("Insertando tareas de ejemplo...")
        tareas_ejemplo = [
            Tarea(titulo='Aprender Flask', descripcion='Repasar rutas, blueprints y renderizado de templates', completada=True, user_id=user1.id),
            Tarea(titulo='Implementar Base de Datos', descripcion='Usar SQLAlchemy y relacionar usuarios con tareas', completada=True, user_id=user1.id),
            Tarea(titulo='Refactorizar Arquitectura', descripcion='Separar lógica en servicios (MVC/Capas) y desacoplar código', completada=True, user_id=user1.id),
            Tarea(titulo='Consumir API desde Cliente', descripcion='Crear cliente de consola con requests y Basic Auth', completada=False, user_id=user1.id),
            Tarea(titulo='Tarea de Admin', descripcion='Administrar la plataforma', completada=False, user_id=user2.id)
        ]
        
        db.session.add_all(tareas_ejemplo)
        db.session.commit()

        print("=======================================")
        print("¡Base de datos poblada exitosamente!")
        print("=======================================")
        print("Puedes iniciar sesión en el cliente con:")
        print(f"Usuario 1: {user1_name}  |  Contraseña: {user1_pass}")
        print(f"Usuario 2: {user2_name}  |  Contraseña: {user2_pass}")

if __name__ == '__main__':
    seed_database()
