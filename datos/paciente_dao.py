from  entidades.pacientes import Paciente

class PacienteDAO:

    _pacientes: list[Paciente] = []

    def agregar_paciente(self, paciente: Paciente):
        self._pacientes.append(paciente)
        return paciente
    
    def obtener_pacientes(self) -> list[Paciente]:
        return self._pacientes
    
    def actualizar_paciente(self, paciente_actualizado: Paciente):
        for i, paciente in enumerate(self._pacientes):
            if paciente.id == paciente_actualizado.id:
                self._pacientes[i] = paciente_actualizado
                return True
        return False