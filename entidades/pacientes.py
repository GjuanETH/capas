from dataclasses import dataclass, field
from datetime import date
import itertools

id_generator = itertools.count(1)  # Generador de IDs únicos, comenzando desde 1

@dataclass
class Paciente:
    #datos de la entidad Paciente
    id: int = field(init=False, default_factory=lambda: next(id_generator)) #para generar un ID único y no tener que pasarlo al crear el objeto
    nombres: str
    apellidos: str
    numero_identificacion: str
    fecha_nacimiento: date
