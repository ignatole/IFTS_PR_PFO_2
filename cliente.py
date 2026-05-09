import requests
from requests.auth import HTTPBasicAuth

class ApiClient:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
        self.usuario_actual = None
        self.contraseña_actual = None

    def registrar(self, usuario, contraseña):
        payload = {'usuario': usuario, 'contraseña': contraseña}
        try:
            response = requests.post(f"{self.base_url}/registro", json=payload)
            return response.status_code, response.json()
        except requests.ConnectionError:
            return 0, {'error': 'No se pudo conectar al servidor Flask.'}

    def login(self, usuario, contraseña):
        payload = {'usuario': usuario, 'contraseña': contraseña}
        try:
            response = requests.post(f"{self.base_url}/login", json=payload)
            if response.status_code == 200:
                self.usuario_actual = usuario
                self.contraseña_actual = contraseña
            return response.status_code, response.json()
        except requests.ConnectionError:
            return 0, {'error': 'No se pudo conectar al servidor Flask.'}
            
    def logout(self):
        self.usuario_actual = None
        self.contraseña_actual = None

    def get_tareas(self):
        if not self.usuario_actual or not self.contraseña_actual:
            return 401, "No autenticado", None
            
        try:
            auth = HTTPBasicAuth(self.usuario_actual, self.contraseña_actual)
            response = requests.get(f"{self.base_url}/tareas", auth=auth)
            
            if response.status_code == 200:
                return response.status_code, response.text, None
            else:
                try:
                    error_msg = response.json().get('error', 'Desconocido')
                    return response.status_code, None, error_msg
                except ValueError:
                    return response.status_code, None, "Error en el servidor"
        except requests.ConnectionError:
            return 0, None, 'No se pudo conectar al servidor Flask.'

def menu():
    cliente = ApiClient()
    
    while True:
        print("\n" + "="*30)
        print("   SISTEMA DE GESTIÓN DE TAREAS")
        print("="*30)
        
        if cliente.usuario_actual:
            print(f"Estado: LOGUEADO como '{cliente.usuario_actual}'")
        else:
            print("Estado: NO AUTENTICADO")
            
        print("-" * 30)
        print("1. Registrarse")
        print("2. Iniciar sesión")
        print("3. Ver mis tareas (/tareas)")
        print("4. Cerrar sesión")
        print("5. Salir")
        print("-" * 30)
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            print("\n--- Registro de Nuevo Usuario ---")
            usuario = input("Ingrese su nuevo nombre de usuario: ")
            contraseña = input("Ingrese su nueva contraseña: ")
            status, data = cliente.registrar(usuario, contraseña)
            if status == 201:
                print("Éxito:", data.get('mensaje'))
            else:
                print(f"Error ({status}):", data.get('error'))
                
        elif opcion == '2':
            print("\n--- Iniciar Sesión ---")
            usuario = input("Ingrese usuario: ")
            contraseña = input("Ingrese contraseña: ")
            status, data = cliente.login(usuario, contraseña)
            if status == 200:
                print("Éxito:", data.get('mensaje'))
            else:
                print(f"Error ({status}):", data.get('error'))
                
        elif opcion == '3':
            status, html_text, error = cliente.get_tareas()
            if status == 200:
                print("\n>> Respuesta Exitosa del Servidor:\n")
                print(html_text)
            elif status == 401 and not error:
                print("Debes iniciar sesión primero para ver tus tareas.")
            else:
                print(f"Acceso Denegado ({status}): {error}")
                
        elif opcion == '4':
            if cliente.usuario_actual:
                cliente.logout()
                print("Sesión cerrada exitosamente.")
            else:
                print("No hay ninguna sesión activa para cerrar.")
                
        elif opcion == '5':
            print("Saliendo de la aplicación cliente...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == '__main__':
    menu()
