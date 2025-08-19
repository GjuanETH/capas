from entidades.pacientes import Paciente
from datos.paciente_dao import PacienteDAO
from datetime import date

class PacienteBLL:
    """
    Capa de Lógica de Negocio para Paciente.
    """

    def __init__(self):
        self._paciente_dao = PacienteDAO()

    def _validar_paciente(self, paciente: Paciente) -> list[str]:
        """
        Función centralizada para validar los datos de un objeto Paciente.
        """
        errores = []

        # --- 1. Limpieza de datos (eliminar espacios y estandarizar formato) ---
        paciente.nombres = paciente.nombres.strip().title()
        paciente.apellidos = paciente.apellidos.strip().title()
        paciente.numero_identificacion = paciente.numero_identificacion.strip()

        # --- 2. Validaciones ---
        if not all([paciente.nombres, paciente.apellidos, paciente.numero_identificacion]):
            errores.append("Nombre, Apellido e Identificación son obligatorios.")
        
        # Longitud de los campos
        if len(paciente.nombres) > 50 or len(paciente.apellidos) > 50:
            errores.append("El nombre y el apellido no deben exceder los 50 caracteres.")
        if len(paciente.numero_identificacion) > 15:
            errores.append("El número de identificación no debe exceder los 15 dígitos.")
        
        # Formato de nombres (solo letras y espacios)
        if not paciente.nombres.replace(' ', '').isalpha() or not paciente.apellidos.replace(' ', '').isalpha():
            errores.append("El nombre y el apellido solo deben contener letras y espacios.")
        
        # Formato de identificación (solo números)
        if not paciente.numero_identificacion.isdigit():
            errores.append("El número de identificación solo debe contener números.")

        # Rango de edad lógico
        try:
            edad = (date.today() - paciente.fecha_nacimiento).days / 365.25
            if not (0 <= edad < 120):
                errores.append("La fecha de nacimiento resulta en una edad no válida (debe ser entre 0 y 119 años).")
        except TypeError:
            errores.append("La fecha de nacimiento no es válida.")
        
        # Comprobación de unicidad del número de identificación
        paciente_existente = self._paciente_dao.obtener_por_identificacion(paciente.numero_identificacion)
        if paciente_existente:
            if not paciente.id: # Creando un nuevo paciente
                errores.append(f"Ya existe un paciente con el número de identificación '{paciente.numero_identificacion}'.")
            elif paciente_existente.id != paciente.id: # Actualizando un paciente
                errores.append(f"El número de identificación '{paciente.numero_identificacion}' ya está en uso por otro paciente.")
        
        return errores

    def registrar_paciente(self, paciente: Paciente) -> str:
        """Usa la función de validación antes de registrar."""
        paciente.id = None 
        errores = self._validar_paciente(paciente)
        if errores:
            # Si hay errores, los une todos en un solo mensaje
            return "Error de validación: " + "; ".join(errores)
        
        # Si no hay errores, procede a agregar
        self._paciente_dao.agregar(paciente)
        return "Paciente registrado exitosamente."

    def modificar_paciente(self, paciente: Paciente) -> str:
        """Usa la función de validación antes de actualizar."""
        if not paciente.id:
            return "Error: El paciente debe tener un ID para poder actualizarlo."
            
        errores = self._validar_paciente(paciente)
        if errores:
            return "Error de validación: " + "; ".join(errores)
            
        self._paciente_dao.actualizar(paciente)
        return "Paciente actualizado exitosamente."

    def consultar_pacientes(self) -> list[Paciente]:
        """Consulta y devuelve todos los pacientes."""
        return self._paciente_dao.obtener_todos()

    def buscar_paciente_por_id(self, identificacion: str) -> Paciente | None:
        """
        Busca un único paciente por su número de identificación exacto.
        Limpia el término antes de pasarlo a la capa de datos.
        """
        return self._paciente_dao.obtener_por_identificacion(identificacion.strip())

    def remover_paciente(self, id: int) -> str:
        """Verifica si un paciente existe y, si es así, lo elimina."""
        if not self._paciente_dao.obtener_por_id(id):
            return f"Error: No se encontró ningún paciente con el ID {id}."
        
        self._paciente_dao.eliminar(id)
        return f"Paciente con ID {id} eliminado exitosamente."