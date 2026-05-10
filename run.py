from app import app
from app.database import init_db

if __name__ == '__main__':
    # Inicializar la base de datos y correr el servidor en modo debug
    init_db(app)
    app.run(debug=True)
