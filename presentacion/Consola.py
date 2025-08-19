from logica.paciente_bll import PacienteBLL
from entidades.pacientes import Paciente
from datetime import datetime

class VistaConsola:
    """
    Capa de presentación que interactúa con el usuario a través de la consola.
    """

    def __init__(self):
        self.logica = PacienteBLL()

    def _limpiar_pantalla(self):
        print("\n" * 20)

    def _mostrar_pacientes(self, titulo="--- Lista de Pacientes Atendidos ---"):
        """Función auxiliar para mostrar la lista completa de pacientes."""
        print(titulo)
        pacientes = self.logica.consultar_pacientes()
        if not pacientes:
            print("No hay pacientes registrados.")
        else:
            print(f"{'ID':<5} {'Nombres':<20} {'Apellidos':<20} {'Identificación':<20}")
            print("-" * 65)
            for p in pacientes:
                print(f"{p.id:<5} {p.nombres:<20} {p.apellidos:<20} {p.numero_identificacion:<20}")
        print("-" * 65)
        input("\nPresione Enter para continuar...")

    def registrar_nuevo_paciente(self):
        # ... (este método no cambia) ...
        self._limpiar_pantalla()
        print("\n--- Registro de Nuevo Paciente ---")
        nombres = input("Nombres: ")
        apellidos = input("Apellidos: ")
        identificacion = input("Número de Identificación: ")
        
        while True:
            fecha_str = input("Fecha de Nacimiento (YYYY-MM-DD): ")
            try:
                fecha_nacimiento = datetime.strptime(fecha_str, "%Y-%m-%d").date()
                break
            except ValueError:
                print("Error: Formato de fecha incorrecto. Por favor, use YYYY-MM-DD.")

        nuevo_paciente = Paciente(
            nombres=nombres,
            apellidos=apellidos,
            numero_identificacion=identificacion,
            fecha_nacimiento=fecha_nacimiento
        )
        
        resultado = self.logica.registrar_paciente(nuevo_paciente)
        print(f"\n>> {resultado}")
        input("\nPresione Enter para continuar...")

    def actualizar_paciente(self):
        # ... (este método no cambia) ...
        self._limpiar_pantalla()
        self._mostrar_pacientes(titulo="--- Seleccione el Paciente a Actualizar ---")
        
        try:
            paciente_id = int(input("\nIngrese el ID del paciente que desea actualizar: "))
        except ValueError:
            print("Error: ID no válido.")
            input("\nPresione Enter para continuar...")
            return

        paciente_existente = self.logica.consultar_paciente_por_id(paciente_id)
        if not paciente_existente:
            print(f"Error: No se encontró un paciente con el ID {paciente_id}.")
            input("\nPresione Enter para continuar...")
            return

        print("\n--- Ingrese los nuevos datos (deje en blanco para no cambiar) ---")
        nombres = input(f"Nombres [{paciente_existente.nombres}]: ") or paciente_existente.nombres
        apellidos = input(f"Apellidos [{paciente_existente.apellidos}]: ") or paciente_existente.apellidos
        identificacion = input(f"Identificación [{paciente_existente.numero_identificacion}]: ") or paciente_existente.numero_identificacion
        
        fecha_str = input(f"Fecha Nacimiento (YYYY-MM-DD) [{paciente_existente.fecha_nacimiento}]: ")
        if not fecha_str:
            fecha_nacimiento = paciente_existente.fecha_nacimiento
        else:
            try:
                fecha_nacimiento = datetime.strptime(fecha_str, "%Y-%m-%d").date()
            except ValueError:
                print("Error: Formato de fecha incorrecto. No se actualizará la fecha.")
                fecha_nacimiento = paciente_existente.fecha_nacimiento

        paciente_actualizado = Paciente(nombres, apellidos, identificacion, fecha_nacimiento)
        paciente_actualizado.id = paciente_id

        resultado = self.logica.modificar_paciente(paciente_actualizado)
        print(f"\n>> {resultado}")
        input("\nPresione Enter para continuar...")

    def eliminar_paciente(self):
        # ... (este método no cambia) ...
        self._limpiar_pantalla()
        self._mostrar_pacientes(titulo="--- Seleccione el Paciente a Eliminar ---")

        try:
            paciente_id = int(input("\nIngrese el ID del paciente que desea eliminar: "))
        except ValueError:
            print("Error: ID no válido.")
            input("\nPresione Enter para continuar...")
            return

        paciente_existente = self.logica.consultar_paciente_por_id(paciente_id)
        if not paciente_existente:
            print(f"Error: No se encontró un paciente con el ID {paciente_id}.")
            input("\nPresione Enter para continuar...")
            return
            
        confirmacion = input(f"¿Está seguro de que desea eliminar a {paciente_existente.nombres} {paciente_existente.apellidos}? (s/n): ").lower()
        
        if confirmacion == 's':
            resultado = self.logica.remover_paciente(paciente_id)
            print(f"\n>> {resultado}")
        else:
            print("\nOperación cancelada.")
        
        input("\nPresione Enter para continuar...")
        
    def buscar_paciente_especifico(self):
        """Pide un número de identificación y muestra los datos del paciente si existe."""
        self._limpiar_pantalla()
        print("\n--- Búsqueda de Paciente por Identificación ---")
        identificacion = input("Ingrese el número de identificación a buscar: ")

        if not identificacion:
            print("El número de identificación no puede estar vacío.")
            input("\nPresione Enter para continuar...")
            return
        
        paciente = self.logica.buscar_paciente_por_id(identificacion)
        
        if not paciente:
            print(f"\nNo se encontró ningún paciente con la identificación '{identificacion}'.")
        else:
            print("\n--- Paciente Encontrado ---")
            print(f"{'ID':<5} {'Nombres':<20} {'Apellidos':<20} {'Identificación':<20}")
            print("-" * 65)
            print(f"{paciente.id:<5} {paciente.nombres:<20} {paciente.apellidos:<20} {paciente.numero_identificacion:<20}")
            print("-" * 65)

        input("\nPresione Enter para continuar...")

    def menu_principal(self):
        """Muestra el menú principal y gestiona la interacción con el usuario."""
        while True:
            self._limpiar_pantalla()
            print("\n===== Sistema de Registro de Pacientes (INS) =====")
            print("1. Registrar nuevo paciente")
            print("2. Ver todos los pacientes")
            print("3. Actualizar datos de un paciente")
            print("4. Eliminar un paciente")
            print("5. Buscar paciente por identificación")
            print("6. Salir")
            opcion = input("Seleccione una opción: ")

            if opcion == '1':
                self.registrar_nuevo_paciente()
            elif opcion == '2':
                self._mostrar_pacientes()
            elif opcion == '3':
                self.actualizar_paciente()
            elif opcion == '4':
                self.eliminar_paciente()
            elif opcion == '5':
                self.buscar_paciente_especifico()
            elif opcion == '6':
                print("Saliendo del sistema...")
                break
            else:
                print("Opción no válida. Intente de nuevo.")
                input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    vista = VistaConsola()
    vista.menu_principal()