# Programación sobre Redes - PFO 2: Sistema de Gestión de Tareas
Ignacio Toledo Roll | Comisión 3B

## Descripción
API REST desarrollada con Flask que permite registrar usuarios, iniciar sesión y gestionar acceso a una vista de tareas.
Incluye autenticación con contraseñas hasheadas, persistencia en SQLite y un cliente en consola.

## Requisitos
* Python 3
* Librerías:
  * flask
  * flask-sqlalchemy
  * werkzeug
  * requests

## Instalación

1. **Navegar a la carpeta del proyecto**:
   ```bash
   cd IFTS_PR_PFO_2
   ```

2. **Instalar las dependencias**:
   Instala las librerías necesarias utilizando el archivo `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

## Estructura del Proyecto
* `app.py`: Archivo principal para ejecutar la API Flask
* `routes.py`: Definición de los endpoints
* `models.py`: Modelos de la base de datos (User y Tarea)
* `auth_service.py` / `database.py`: Lógica de negocio y base de datos
* `seeder.py`: Script para inicializar la base de datos con datos de prueba
* `cliente.py`: Cliente en consola para interactuar con la API
* `templates/`: Plantillas HTML (`tareas.html`)
* `instance/database.db`: Base de datos SQLite

## Ejecución
1. **Inicializar la base de datos**:
   ```bash
   python seeder.py
   ```
   *(Este script genera usuarios y contraseñas aleatorias. ¡Anotalas!)*

2. **Iniciar el servidor**:
   ```bash
   python app.py
   ```
   Servidor disponible en: http://127.0.0.1:5000

3. **Cliente en consola**
```bash
python cliente.py
```
Opciones disponibles:
1. Registrarse
2. Iniciar sesión
3. Ver mis tareas (/tareas)
4. Cerrar sesión
5. Salir

Se mostrarán las respuestas de la API o el HTML renderizado directamente en la consola. Se sugiere usar el primer usuario generado con el seeder para visualizar las tareas.

## Endpoints
* `POST /registro` → Registro de usuario (espera JSON)
* `POST /login` → Inicio de sesión (espera JSON)
* `GET /tareas` → Vista HTML con la lista de tareas (Requiere Basic Auth)

## Base de datos
SQLite (`instance/database.db`) mediante Flask-SQLAlchemy

**Tabla user:**
* id
* username
* password_hash

**Tabla tarea:**
* id
* titulo
* descripcion
* completada
* user_id (clave foránea a user)

## Funcionalidades
* API REST con Flask
* Registro y login de usuarios
* Contraseñas protegidas con hash
* Persistencia en SQLite
* Cliente web (HTML + fetch)
* Cliente en consola (requests)
* Manejo básico de errores

## Respuestas conceptuales

**¿Por qué hashear contraseñas?**
* No se almacenan en texto plano
* Protege al usuario si roban la base de datos
* Es una práctica estándar de seguridad
* Evita accesos no autorizados

**Ventajas de SQLite**
* No requiere instalación de servidor
* Fácil de usar
* Ideal para proyectos pequeños
* Portátil (un solo archivo `.db`)
* Integración directa con Python
