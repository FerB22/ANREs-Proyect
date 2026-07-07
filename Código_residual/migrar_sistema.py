# migrar_sistema.py
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "anre.db")

def ejecutar_migracion():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 1. Crear tabla de configuración global si no existe
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS configuracion (
            clave TEXT PRIMARY KEY,
            valor TEXT
        )
    """)
    cursor.execute("INSERT OR IGNORE INTO configuracion (clave, valor) VALUES ('ano_actual', '2026')")
    cursor.execute("INSERT OR IGNORE INTO configuracion (clave, valor) VALUES ('semana_global', '1')")

    # 2. Añadir nuevas columnas a la tabla personajes de forma segura
    columnas_nuevas = [
        ("ano_nacimiento", "INTEGER DEFAULT 2000"),
        ("semana_alta", "INTEGER"),
        ("secuela_psicologica", "TEXT DEFAULT 'Estable'")
    ]
    
    for col_nombre, col_tipo in columnas_nuevas:
        try:
            cursor.execute(f"ALTER TABLE personajes ADD COLUMN {col_nombre} {col_tipo}")
            print(f"Columna '{col_nombre}' añadida con éxito.")
        except sqlite3.OperationalError:
            print(f"La columna '{col_nombre}' ya existía.")

    # 3. Actualizar estados antiguos a la nueva máquina de estados
    cursor.execute("UPDATE personajes SET estado = 'Disponible' WHERE estado = 'Activo' OR estado IS NULL")
    
    conn.commit()
    conn.close()
    print("MIGRACIÓN COMPLETADA CON ÉXITO. Ya puedes iniciar la aplicación.")

if __name__ == '__main__':
    ejecutar_migracion()