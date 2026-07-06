import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "anre.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Actualizar estados antiguos a los nuevos
cursor.execute("UPDATE personajes SET estado = 'Disponible' WHERE estado = 'Activo'")
cursor.execute("UPDATE personajes SET estado = 'Retirado' WHERE estado IN ('Caído', 'Desaparecido')")

conn.commit()
conn.close()
print("Base de datos actualizada con los nuevos estados.")