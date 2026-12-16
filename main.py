# main.py
# Punto de entrada del sistema
print("=== SEMAFA Sistema de Gestión de Software ===")
print("Versión 1.2 Con Login y Autenticación de Permisos")
import login
import auth

def mostrar_menu():
    print("1. Iniciar Sesión")
    print("2. Registrar Usuario")
    print("3. Salir")

if __name__ == "__main__":
    mostrar_menu()
    if login.solicitar_login():
        print("Permiso crear (admin):", auth.verificar_permiso("admin", "crear"))
