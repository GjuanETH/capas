import mysql.connector
from entidades.pacientes import Paciente
from datetime import datetime

class PacienteDAO:
    """
    Capa de Acceso a Datos para Paciente usando MySQL.
    """
    
    def __init__(self):
        """Configuración de la conexión a la base de datos MySQL."""
        self._db_config = {
            'host': 'localhost',
            'user': 'root',       # Usuario por defecto en XAMPP
            'password': '',     # Contraseña por defecto en XAMPP es vacía
            'database': 'pacientes'
        }

    def _get_connection(self):
        """Crea y devuelve una conexión a la base de datos."""
        return mysql.connector.connect(**self._db_config)
    
    def agregar(self, paciente: Paciente):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            sql = "INSERT INTO pacientes (nombres, apellidos, numero_identificacion, fecha_nacimiento) VALUES (%s, %s, %s, %s)"
            datos = (paciente.nombres, paciente.apellidos, paciente.numero_identificacion, paciente.fecha_nacimiento)
            cursor.execute(sql, datos)
            conn.commit()

    def obtener_todos(self) -> list[Paciente]:
        pacientes = []
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, nombres, apellidos, numero_identificacion, fecha_nacimiento FROM pacientes")
            filas = cursor.fetchall()
            
            for fila in filas:
                p = Paciente(nombres=fila[1], apellidos=fila[2], numero_identificacion=fila[3], fecha_nacimiento=fila[4])
                p.id = fila[0]
                pacientes.append(p)
            
            return pacientes

    def obtener_por_id(self, id: int) -> Paciente | None:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            sql = "SELECT id, nombres, apellidos, numero_identificacion, fecha_nacimiento FROM pacientes WHERE id = %s"
            cursor.execute(sql, (id,))
            fila = cursor.fetchone()
            
            if fila:
                p = Paciente(nombres=fila[1], apellidos=fila[2], numero_identificacion=fila[3], fecha_nacimiento=fila[4])
                p.id = fila[0]
                return p
            return None

    def obtener_por_identificacion(self, identificacion: str) -> Paciente | None:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            sql = "SELECT id, nombres, apellidos, numero_identificacion, fecha_nacimiento FROM pacientes WHERE numero_identificacion = %s"
            cursor.execute(sql, (identificacion,))
            fila = cursor.fetchone()
            
            if fila:
                p = Paciente(nombres=fila[1], apellidos=fila[2], numero_identificacion=fila[3], fecha_nacimiento=fila[4])
                p.id = fila[0]
                return p
            return None

    def actualizar(self, paciente: Paciente):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            sql = "UPDATE pacientes SET nombres = %s, apellidos = %s, numero_identificacion = %s, fecha_nacimiento = %s WHERE id = %s"
            datos = (paciente.nombres, paciente.apellidos, paciente.numero_identificacion, paciente.fecha_nacimiento, paciente.id)
            cursor.execute(sql, datos)
            conn.commit()

    def eliminar(self, id: int):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            sql = "DELETE FROM pacientes WHERE id = %s"
            cursor.execute(sql, (id,))
            conn.commit()
    
    def buscar_por_termino(self, termino: str) -> list[Paciente]:
        pacientes = []
        with self._get_connection() as conn:
            cursor = conn.cursor()
            sql = "SELECT id, nombres, apellidos, numero_identificacion, fecha_nacimiento FROM pacientes WHERE nombres LIKE %s OR apellidos LIKE %s OR numero_identificacion LIKE %s"
            termino_busqueda = f"%{termino}%"
            cursor.execute(sql, (termino_busqueda, termino_busqueda, termino_busqueda))
            filas = cursor.fetchall()
            
            for fila in filas:
                p = Paciente(nombres=fila[1], apellidos=fila[2], numero_identificacion=fila[3], fecha_nacimiento=fila[4])
                p.id = fila[0]
                pacientes.append(p)
            
            return pacientes