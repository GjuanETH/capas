import sqlite3
from entidades.pacientes import Paciente
from datetime import datetime

class PacienteDAO:
    """
    Capa de Acceso a Datos para Paciente usando SQLite.
    Es la única capa que interactúa directamente con la base de datos.
    """
    
    def __init__(self, db_path='hospital.db'):
        """Inicializa la DAO con la ruta a la base de datos."""
        self.db_path = db_path

    def _get_connection(self):
        """Crea y devuelve una conexión a la base de datos."""
        return sqlite3.connect(self.db_path)
    
    def agregar(self, paciente: Paciente):
        """Agrega un nuevo paciente a la base de datos."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            sql = "INSERT INTO pacientes (nombres, apellidos, numero_identificacion, fecha_nacimiento) VALUES (?, ?, ?, ?)"
            datos = (paciente.nombres, paciente.apellidos, paciente.numero_identificacion, paciente.fecha_nacimiento)
            cursor.execute(sql, datos)
            conn.commit()

    def obtener_todos(self) -> list[Paciente]:
        """Devuelve todos los pacientes de la base de datos como una lista de objetos Paciente."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, nombres, apellidos, numero_identificacion, fecha_nacimiento FROM pacientes")
            filas = cursor.fetchall()
            
            pacientes = []
            for fila in filas:
                fecha_nacimiento_obj = datetime.strptime(fila[4], '%Y-%m-%d').date()
                p = Paciente(
                    nombres=fila[1],
                    apellidos=fila[2],
                    numero_identificacion=fila[3],
                    fecha_nacimiento=fecha_nacimiento_obj
                )
                p.id = fila[0]
                pacientes.append(p)
            
            return pacientes

    def obtener_por_id(self, id: int) -> Paciente | None:
        """Obtiene un paciente por su ID. Devuelve None si no se encuentra."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            sql = "SELECT id, nombres, apellidos, numero_identificacion, fecha_nacimiento FROM pacientes WHERE id = ?"
            cursor.execute(sql, (id,))
            fila = cursor.fetchone()
            
            if fila:
                fecha_nacimiento_obj = datetime.strptime(fila[4], '%Y-%m-%d').date()
                p = Paciente(
                    nombres=fila[1],
                    apellidos=fila[2],
                    numero_identificacion=fila[3],
                    fecha_nacimiento=fecha_nacimiento_obj
                )
                p.id = fila[0]
                return p
            return None

    def obtener_por_identificacion(self, identificacion: str) -> Paciente | None:
        """Busca un paciente por su número de identificación."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            sql = "SELECT id, nombres, apellidos, numero_identificacion, fecha_nacimiento FROM pacientes WHERE numero_identificacion = ?"
            cursor.execute(sql, (identificacion,))
            fila = cursor.fetchone()
            
            if fila:
                fecha_nacimiento_obj = datetime.strptime(fila[4], '%Y-%m-%d').date()
                p = Paciente(
                    nombres=fila[1],
                    apellidos=fila[2],
                    numero_identificacion=fila[3],
                    fecha_nacimiento=fecha_nacimiento_obj
                )
                p.id = fila[0]
                return p
            return None

    def actualizar(self, paciente: Paciente):
        """Actualiza los datos de un paciente existente en la base de datos."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            sql = """
            UPDATE pacientes
            SET nombres = ?, apellidos = ?, numero_identificacion = ?, fecha_nacimiento = ?
            WHERE id = ?
            """
            datos = (
                paciente.nombres, 
                paciente.apellidos, 
                paciente.numero_identificacion, 
                paciente.fecha_nacimiento, 
                paciente.id
            )
            cursor.execute(sql, datos)
            conn.commit()

    def eliminar(self, id: int):
        """Elimina un paciente de la base de datos por su ID."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            sql = "DELETE FROM pacientes WHERE id = ?"
            cursor.execute(sql, (id,))
            conn.commit()

    def buscar_por_termino(self, termino: str) -> list[Paciente]:
        """Busca pacientes cuyo nombre, apellido o ID coincida parcialmente."""
        pacientes = []
        with self._get_connection() as conn:
            cursor = conn.cursor()
            sql = "SELECT id, nombres, apellidos, numero_identificacion, fecha_nacimiento FROM pacientes WHERE nombres LIKE ? OR apellidos LIKE ? OR numero_identificacion LIKE ?"
            termino_busqueda = f"%{termino}%"
            cursor.execute(sql, (termino_busqueda, termino_busqueda, termino_busqueda))
            filas = cursor.fetchall()
            
            for fila in filas:
                fecha_nacimiento_obj = datetime.strptime(fila[4], '%Y-%m-%d').date()
                p = Paciente(
                    nombres=fila[1],
                    apellidos=fila[2],
                    numero_identificacion=fila[3],
                    fecha_nacimiento=fecha_nacimiento_obj
                )
                p.id = fila[0]
                pacientes.append(p)
            
            return pacientes