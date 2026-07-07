import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "anre.db")

def reset_tiempo():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Restablecer el año a 2040 y la semana a 1
    cursor.execute("UPDATE configuracion SET valor = '2040' WHERE clave = 'ano_actual'")
    cursor.execute("UPDATE configuracion SET valor = '1' WHERE clave = 'semana_global'")
    
    conn.commit()
    conn.close()
    print("¡El tiempo del universo ha sido restablecido al Año 2040, Semana 1!")

if __name__ == '__main__':
    reset_tiempo()