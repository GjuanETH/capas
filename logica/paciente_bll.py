from entidades.pacientes import Paciente
from datos.paciente_dao import PacienteDAO
from datetime import date

class PacienteBLL:
    """
    Capa de Lógica de Negocio para Paciente.
    Aplica las reglas de negocio antes de interactuar con la capa de datos.
    """

    def __init__(self):
        self._paciente_dao = PacienteDAO()

    def _limpiar_y_formatear_nombre(self, nombre: str) -> str:
        if not isinstance(nombre, str) or not nombre:
            return ""

        # 1. Elimina espacios al inicio/final y contrae espacios múltiples internos
        nombre_limpio = " ".join(nombre.strip().split())

        # 2. Detecta y corrige el patrón "l e t r a por l e t r a"
        palabras = nombre_limpio.split(' ')
        # Si hay más de una "palabra" y todas son de una sola letra, las unimos.
        if len(palabras) > 1 and all(len(p) == 1 for p in palabras):
            nombre_corregido = "".join(palabras)
        else:
            nombre_corregido = nombre_limpio

        # 3. Aplica el formato de título final
        return nombre_corregido.title()

    def _validar_paciente(self, paciente: Paciente) -> list[str]:
        """
        Función centralizada para validar los datos de un objeto Paciente.
        Devuelve una lista con todos los errores encontrados.
        """
        errores = []

        # --- 1. Limpieza y formateo de datos ---
        paciente.nombres = self._limpiar_y_formatear_nombre(paciente.nombres)
        paciente.apellidos = self._limpiar_y_formatear_nombre(paciente.apellidos)
        paciente.numero_identificacion = paciente.numero_identificacion.strip()

        # --- 2. Validaciones (se ejecutan sobre los datos ya limpios) ---
        if not all([paciente.nombres, paciente.apellidos, paciente.numero_identificacion]):
            errores.append("Nombre, Apellido e Identificación son obligatorios.")
        
        if len(paciente.nombres) > 50 or len(paciente.apellidos) > 50:
            errores.append("El nombre y el apellido no deben exceder los 50 caracteres.")
        if len(paciente.numero_identificacion) > 15:
            errores.append("El número de identificación no debe exceder los 15 dígitos.")
        
        if not paciente.nombres.replace(' ', '').isalpha() or not paciente.apellidos.replace(' ', '').isalpha():
            errores.append("El nombre y el apellido solo deben contener letras y espacios.")
        
        if not paciente.numero_identificacion.isdigit():
            errores.append("El número de identificación solo debe contener números.")
        
        try:
            edad = (date.today() - paciente.fecha_nacimiento).days / 365.25
            if not (0 <= edad < 120):
                errores.append("La fecha de nacimiento resulta en una edad no válida (debe ser entre 0 y 119 años).")
        except (TypeError, AttributeError):
            errores.append("La fecha de nacimiento no es válida.")
        
        paciente_existente = self._paciente_dao.obtener_por_identificacion(paciente.numero_identificacion)
        if paciente_existente:
            if not paciente.id:
                errores.append(f"Ya existe un paciente con el número de identificación '{paciente.numero_identificacion}'.")
            elif paciente_existente.id != paciente.id:
                errores.append(f"El número de identificación '{paciente.numero_identificacion}' ya está en uso por otro paciente.")
        
        return errores

    def registrar_paciente(self, paciente: Paciente) -> str:
        """Usa la función de validación antes de registrar."""
        paciente.id = None 
        errores = self._validar_paciente(paciente)
        if errores:
            return "Error de validación: " + "; ".join(errores)
        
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

    def consultar_paciente_por_id(self, id: int) -> Paciente | None:
        """Consulta y devuelve un paciente por su ID."""
        return self._paciente_dao.obtener_por_id(id)

    def remover_paciente(self, id: int) -> str:
        """Verifica si un paciente existe y, si es así, lo elimina."""
        if not self._paciente_dao.obtener_por_id(id):
            return f"Error: No se encontró ningún paciente con el ID {id}."
        
        self._paciente_dao.eliminar(id)
        return f"Paciente con ID {id} eliminado exitosamente."

    def buscar_pacientes(self, termino: str) -> list[Paciente]:
        """Busca pacientes que coincidan con un término de búsqueda general."""
        return self._paciente_dao.buscar_por_termino(termino.strip())

    def buscar_paciente_por_identificacion(self, identificacion: str) -> Paciente | None:
        """Busca un único paciente por su número de identificación exacto."""
        return self._paciente_dao.obtener_por_identificacion(identificacion.strip())