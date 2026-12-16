cat << 'EOF' > main.py
# main.py
# Punto de entrada del sistema
print("=== SEMAFA Sistema de Gestión de Software ===")
print("Versión 1.0 Inicializada correctamente")
import login

def mostrar_menu():
    print("1. Iniciar Sesión")
    print("2. Registrar Usuario")
    print("3. Salir")

if __name__ == "__main__":
    mostrar_menu()
    login.solicitar_login()
EOF
