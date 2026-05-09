from flask import Flask
from database import db, init_db
from routes import bp

app = Flask(__name__)

# Configuración de SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar SQLAlchemy con la app
db.init_app(app)

# Registrar los Blueprints
app.register_blueprint(bp)

if __name__ == '__main__':
    # Inicializar la base de datos y correr el servidor en modo debug
    init_db(app)
    app.run(debug=True)
