from logica.paciente_bll import LogicaPacientes
from entidades.pacientes import Paciente   
from datetime import datetime

class VistaConsola:
    def __init__(self):
        self.logica_pacientes = LogicaPacientes()

    def registrar_paciente(self):
        nombre = input("Ingrese el nombre del paciente: ")
        apellido = input("Ingrese el apellido del paciente: ")
        fecha_nacimiento = input("Ingrese la fecha de nacimiento (YYYY-MM-DD): ")
        numero_identificacion = input("Ingrese el número de identificación: ")

        try:
            fecha_nacimiento = datetime.strptime(fecha_nacimiento, "%Y-%m-%d").date()
            nuevo_paciente = Paciente(
                nombre=nombre,
                apellido=apellido,
                fecha_nacimiento=fecha_nacimiento,
                numero_identificacion=numero_identificacion
            )

            resultado = self.logica_pacientes.registrar_paciente(nuevo_paciente)
            print(resultado)

        except ValueError:
            print("Fecha de nacimiento inválida. Use el formato YYYY-MM-DD.")
    
    def consultar_pacientes(self):
        pacientes = self.logica_pacientes.consultar_pacientes()
        if not pacientes:
            print("No hay pacientes registrados.")
        else:
            for paciente in pacientes:
                print(f"ID: {paciente.id}, Nombre: {paciente.nombre}, Apellido: {paciente.apellido}, "
                      f"Fecha de Nacimiento: {paciente.fecha_nacimiento}, ID: {paciente.numero_identificacion}")
    
    def menu_principal(self):
        while True:
            print("\n--- Menú Principal ---")
            print("1. Registrar Paciente")
            print("2. Consultar Pacientes")
            print("3. Salir")
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                self.registrar_paciente()
            elif opcion == "2":
                self.consultar_pacientes()
            elif opcion == "3":
                print("Saliendo del programa.")
                break
            else:
                print("Opción no válida. Intente de nuevo.")
    
if __name__ == "__main__":
    vista = VistaConsola()
    vista.menu_principal()
