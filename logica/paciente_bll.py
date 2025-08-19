from entidades.pacientes import Paciente
from datos.paciente_dao import PacienteDAO
from datetime import date

class LogicaPacientes:
    def __init__(self):
        self.paciente_dao = PacienteDAO()

    def registrar_paciente(self, paciente: Paciente) -> str:
        if not all([paciente.nombre, paciente.apellido, paciente.fecha_nacimiento, paciente.numero_identificacion]):
            return "Todos los campos son obligatorios."
        if paciente.fecha_nacimiento >= date.today():
            return "La fecha de nacimiento no puede ser futura."
        self.paciente_dao.agregar_paciente(paciente)
        return "Paciente registrado exitosamente."
    
    def consultar_pacientes(self) -> list[Paciente]:
        return self.paciente_dao.obtener_pacientes()
    