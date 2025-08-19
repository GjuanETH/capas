import sqlite3


conn = sqlite3.connect('hospital.db')


cursor = conn.cursor()

# Comando SQL para crear la tabla
tabla_pacientes_sql = """
CREATE TABLE IF NOT EXISTS pacientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombres TEXT NOT NULL,
    apellidos TEXT NOT NULL,
    numero_identificacion TEXT NOT NULL UNIQUE,
    fecha_nacimiento DATE NOT NULL
);
"""


cursor.execute(tabla_pacientes_sql)
print("Tabla 'pacientes' creada exitosamente.")


conn.commit()
conn.close()