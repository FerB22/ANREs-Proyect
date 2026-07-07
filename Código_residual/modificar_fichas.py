import sqlite3
import os
import random

# Rutas para conectar a la base de datos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "anre.db")

def modificacion_masiva():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # 1. Obtenemos el tiempo actual del universo para calcular el alta médica
    try:
        semana_actual_row = cursor.execute("SELECT valor FROM configuracion WHERE clave = 'semana_global'").fetchone()
        semana_actual = int(semana_actual_row['valor']) if semana_actual_row else 1
    except:
        semana_actual = 1

    # 2. Seleccionamos hasta 10 personajes
    personajes = cursor.execute("SELECT id, nombre_clave FROM personajes LIMIT 10").fetchall()

    if not personajes:
        print("No hay personajes en la base de datos para modificar.")
        conn.close()
        return

    print(f"⚙️ Iniciando modificación de {len(personajes)} personajes. Semana actual del universo: {semana_actual}")
    print("-" * 50)

    # 3. Iteramos y modificamos
    for i, p in enumerate(personajes):
        # Intercalamos: los pares irán a recuperación, los impares estarán disponibles
        if i % 2 == 0:
            nuevo_estado = "En Recuperación"
            # Les asignamos el alta para dentro de 1 o 2 semanas
            nueva_semana_alta = semana_actual + random.randint(1, 2)
        else:
            nuevo_estado = "Disponible"
            nueva_semana_alta = None  # NULL en la base de datos
            
        cursor.execute('''
            UPDATE personajes 
            SET estado = ?, semana_alta = ?, secuela_psicologica = 'Estable'
            WHERE id = ?
        ''', (nuevo_estado, nueva_semana_alta, p['id']))
        
        texto_alta = f"(Alta asignada: Semana {nueva_semana_alta})" if nueva_semana_alta else ""
        print(f"✔️ {p['nombre_clave']:<20} -> Estado: {nuevo_estado:<15} {texto_alta}")

    conn.commit()
    conn.close()
    print("-" * 50)
    print("✅ ¡Modificación masiva completada con éxito!")

if __name__ == '__main__':
    modificacion_masiva()