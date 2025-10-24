import time

class Usuario:
    """Clase para representar a un usuario del banco."""
    def __init__(self, nombre_usuario, pin):
        self.nombre_usuario = nombre_usuario
        self.pin = pin

class Cuenta:
    """Clase base para las cuentas bancarias."""
    def __init__(self, numero_cuenta, titular, saldo=0.0):
        self.numero_cuenta = numero_cuenta
        self.titular = titular
        self.saldo = saldo

    def depositar(self, cantidad):
        """Añade una cantidad al saldo de la cuenta."""
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Depósito exitoso. Nuevo saldo: ${self.saldo:.2f}")
        else:
            print("El monto del depósito debe ser positivo.")

    def retirar(self, cantidad):
        """Retira una cantidad del saldo de la cuenta."""
        if 0 < cantidad <= self.saldo:
            self.saldo -= cantidad
            print(f"Retiro exitoso. Nuevo saldo: ${self.saldo:.2f}")
        else:
            print("Fondos insuficientes o monto de retiro no válido.")

    def consultar_saldo(self):
        """Muestra el saldo actual de la cuenta."""
        print(f"El saldo de la cuenta {self.numero_cuenta} es: ${self.saldo:.2f}")

class CuentaAhorros(Cuenta):
    """Subclase para cuentas de ahorros con una tasa de interés."""
    def __init__(self, numero_cuenta, titular, saldo=0.0, tasa_interes=0.02):
        super().__init__(numero_cuenta, titular, saldo)
        self.tasa_interes = tasa_interes

    def agregar_interes(self):
        """Calcula y agrega el interés al saldo."""
        interes = self.saldo * self.tasa_interes
        self.saldo += interes
        print(f"Interés de ${interes:.2f} agregado. Nuevo saldo: ${self.saldo:.2f}")

class CuentaCorriente(Cuenta):
    """Subclase para cuentas corrientes."""
    def __init__(self, numero_cuenta, titular, saldo=0.0):
        super().__init__(numero_cuenta, titular, saldo)

class CajeroAutomatico:
    """Clase para simular un cajero automático."""
    def __init__(self):
        self.usuarios = {}
        self.cuentas = {}
        self.usuario_actual = None
        self._cargar_datos_precargados()

    def _cargar_datos_precargados(self):
        """Carga usuarios y cuentas de ejemplo."""
        # Usuarios
        usuario1 = Usuario("usuario1", "1234")
        usuario2 = Usuario("usuario2", "5678")
        self.usuarios[usuario1.nombre_usuario] = usuario1
        self.usuarios[usuario2.nombre_usuario] = usuario2

        # Cuentas
        cuenta1 = CuentaAhorros("CA001", usuario1.nombre_usuario, 1500.0)
        cuenta2 = CuentaCorriente("CC002", usuario2.nombre_usuario, 2500.0)
        self.cuentas[usuario1.nombre_usuario] = cuenta1
        self.cuentas[usuario2.nombre_usuario] = cuenta2

    def iniciar_sesion(self):
        """Maneja el inicio de sesión del usuario."""
        nombre_usuario = input("Ingrese su nombre de usuario: ")
        pin = input("Ingrese su PIN: ")
        usuario = self.usuarios.get(nombre_usuario)
        if usuario and usuario.pin == pin:
            self.usuario_actual = usuario
            print(f"\n¡Bienvenido, {self.usuario_actual.nombre_usuario}!")
            return True
        else:
            print("Nombre de usuario o PIN incorrecto.")
            return False

    def mostrar_menu(self):
        """Muestra el menú de opciones al usuario."""
        print("\n--- Menú del Cajero Automático ---")
        print("1. Consultar Saldo")
        print("2. Depositar Dinero")
        print("3. Retirar Dinero")
        if isinstance(self.cuentas[self.usuario_actual.nombre_usuario], CuentaAhorros):
            print("4. Agregar Interés")
        print("5. Salir")

    def ejecutar(self):
        """Inicia la ejecución del cajero automático."""
        print("--- Bienvenido al Cajero Automático ---")
        if not self.iniciar_sesion():
            return

        cuenta_actual = self.cuentas[self.usuario_actual.nombre_usuario]
        
        

        while True:
            time.sleep(2)
            self.mostrar_menu()
            opcion = input("Por favor, seleccione una opción: ")

            if opcion == '1':
                time.sleep(2)
                cuenta_actual.consultar_saldo()
            elif opcion == '2':
                try:
                    time.sleep(2)
                    cantidad = float(input("Ingrese la cantidad a depositar: "))
                    cuenta_actual.depositar(cantidad)
                except ValueError:
                    print("Por favor, ingrese un número válido.")
            elif opcion == '3':
                try:
                    time.sleep(2)
                    cantidad = float(input("Ingrese la cantidad a retirar: "))
                    cuenta_actual.retirar(cantidad)
                except ValueError:
                    print("Por favor, ingrese un número válido.")
            elif opcion == '4' and isinstance(cuenta_actual, CuentaAhorros):
                time.sleep(2)
                cuenta_actual.agregar_interes()
            elif opcion == '5':
                time.sleep(2)
                print("Gracias por usar el cajero automático. ¡Hasta luego!")
                break
            else:
                print("Opción no válida. Por favor, intente de nuevo.")

# Para iniciar el programa
if __name__ == "__main__":
    mi_cajero = CajeroAutomatico()
    mi_cajero.ejecutar()