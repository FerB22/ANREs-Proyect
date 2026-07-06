import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "anre.db")

class Database:
    @staticmethod
    def get_connection():
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn

class Personaje:
    @staticmethod
    def crear_tabla():
        conn = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS personajes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre_clave TEXT NOT NULL,
                    alias_operativo TEXT,
                    nombre_civil TEXT,
                    ocupacion TEXT NOT NULL,
                    division TEXT NOT NULL,
                    pais_origen TEXT,
                    idioma TEXT,
                    descripcion_breve TEXT,
                    rasgos_personalidad TEXT,
                    historia_resumida TEXT,
                    pasado_urente TEXT,
                    perfil_resiliencia TEXT,
                    intervencion_tecnologica TEXT,
                    relacion_director TEXT,
                    relacion_reva TEXT,
                    rol_tactico TEXT,
                    ano_nacimiento INTEGER,
                    mes_alta INTEGER,
                    ano_alta INTEGER,
                    estado_psicologico TEXT DEFAULT 'Estable',
                    estado TEXT DEFAULT 'Disponible'
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS configuracion (
                    clave TEXT PRIMARY KEY,
                    valor INTEGER
                )
            """)
            cursor.execute("INSERT OR IGNORE INTO configuracion (clave, valor) VALUES ('ano_actual', 2040)")
            cursor.execute("INSERT OR IGNORE INTO configuracion (clave, valor) VALUES ('mes_actual', 1)")

            cursor.execute("PRAGMA table_info(personajes)")
            columnas = [fila[1] for fila in cursor.fetchall()]

            if 'mes_alta' not in columnas:
                cursor.execute("ALTER TABLE personajes ADD COLUMN mes_alta INTEGER")
            if 'ano_alta' not in columnas:
                cursor.execute("ALTER TABLE personajes ADD COLUMN ano_alta INTEGER")
            if 'estado_psicologico' not in columnas:
                cursor.execute("ALTER TABLE personajes ADD COLUMN estado_psicologico TEXT DEFAULT 'Estable'")
            if 'fecha_alta' not in columnas:
                cursor.execute("ALTER TABLE personajes ADD COLUMN fecha_alta TEXT")
            if 'estado' not in columnas:
                cursor.execute("ALTER TABLE personajes ADD COLUMN estado TEXT DEFAULT 'Disponible'")

            conn.commit()
        except sqlite3.Error as e:
            print(f"Error crítico al crear la tabla personajes: {e}")
        finally:
            if conn:
                conn.close()

    @staticmethod
    def obtener_configuracion():
        conn = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor()
            ano = cursor.execute("SELECT valor FROM configuracion WHERE clave = 'ano_actual'").fetchone()
            mes = cursor.execute("SELECT valor FROM configuracion WHERE clave = 'mes_actual'").fetchone()
            return {
                'ano_actual': int(ano['valor']) if ano else 2040,
                'mes_actual': int(mes['valor']) if mes else 1,
            }
        except sqlite3.Error as e:
            print(f"Error al leer la configuración: {e}")
            return {'ano_actual': 2040, 'mes_actual': 1}
        finally:
            if conn:
                conn.close()

    @staticmethod
    def procesar_tiempo(meses=1):
        conn = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor()

            configuracion = Personaje.obtener_configuracion()
            nuevo_mes = configuracion['mes_actual'] + meses
            nuevo_ano = configuracion['ano_actual'] + (nuevo_mes - 1) // 12
            nuevo_mes = ((nuevo_mes - 1) % 12) + 1

            cursor.execute("UPDATE configuracion SET valor = ? WHERE clave = 'ano_actual'", (nuevo_ano,))
            cursor.execute("UPDATE configuracion SET valor = ? WHERE clave = 'mes_actual'", (nuevo_mes,))

            cursor.execute("""
                SELECT id, estado, mes_alta, ano_alta
                FROM personajes
                WHERE estado = 'En Recuperación'
            """)
            personajes_recuperacion = cursor.fetchall()

            for personaje in personajes_recuperacion:
                if personaje['mes_alta'] is None or personaje['ano_alta'] is None:
                    continue

                if (personaje['ano_alta'] < nuevo_ano) or (
                    personaje['ano_alta'] == nuevo_ano and personaje['mes_alta'] <= nuevo_mes
                ):
                    cursor.execute("""
                        UPDATE personajes
                        SET estado = 'Disponible', estado_psicologico = 'Estable'
                        WHERE id = ?
                    """, (personaje['id'],))

            conn.commit()
            return {'ano_actual': nuevo_ano, 'mes_actual': nuevo_mes}
        except sqlite3.Error as e:
            if conn:
                conn.rollback()
            print(f"Error al procesar el tiempo: {e}")
            return {'ano_actual': configuracion['ano_actual'] if 'configuracion' in locals() else 2040,
                    'mes_actual': configuracion['mes_actual'] if 'configuracion' in locals() else 1}
        finally:
            if conn:
                conn.close()

    @staticmethod
    def obtener_todos():
        conn = None
        try:
            conn = Database.get_connection()
            personajes = conn.execute("SELECT * FROM personajes ORDER BY id DESC").fetchall()
            return personajes
        except sqlite3.Error as e:
            print(f"Error al obtener los personajes: {e}")
            return []  # Devolvemos una lista vacía para que la vista no se caiga
        finally:
            if conn:
                conn.close()

    @staticmethod
    def obtener_filtrados_paginados(busqueda="", division="", estado="", pais="", pagina=1, por_pagina=12):
        conn = None
        try:
            conn = Database.get_connection()
            query = "SELECT * FROM personajes WHERE 1=1"
            params = []

            if busqueda:
                query += " AND (nombre_clave LIKE ? OR alias_operativo LIKE ? OR ocupacion LIKE ?)"
                termino = f"%{busqueda}%"
                params.extend([termino, termino, termino])

            if division:
                query += " AND division = ?"
                params.append(division)

            if estado:
                query += " AND estado = ?"
                params.append(estado)
                
            # Nuevo filtro para país
            if pais:
                query += " AND pais_origen = ?"
                params.append(pais)

            query += " ORDER BY id DESC LIMIT ? OFFSET ?"
            offset = (pagina - 1) * por_pagina
            params.extend([por_pagina, offset])

            personajes = conn.execute(query, tuple(params)).fetchall()
            return personajes
        except sqlite3.Error as e:
            print(f"Error al obtener filtrados: {e}")
            return []
        finally:
            if conn:
                conn.close()

    @staticmethod
    def contar_filtrados(busqueda="", division="", estado="", pais=""):
        conn = None
        try:
            conn = Database.get_connection()
            query = "SELECT COUNT(*) as total FROM personajes WHERE 1=1"
            params = []

            if busqueda:
                query += " AND (nombre_clave LIKE ? OR alias_operativo LIKE ? OR ocupacion LIKE ?)"
                termino = f"%{busqueda}%"
                params.extend([termino, termino, termino])

            if division:
                query += " AND division = ?"
                params.append(division)

            if estado:
                query += " AND estado = ?"
                params.append(estado)
                
            # Nuevo filtro para país
            if pais:
                query += " AND pais_origen = ?"
                params.append(pais)

            resultado = conn.execute(query, tuple(params)).fetchone()
            return resultado['total']
        except sqlite3.Error as e:
            print(f"Error al contar: {e}")
            return 0
        finally:
            if conn:
                conn.close()

    @staticmethod
    def obtener_por_id(personaje_id):
        conn = None
        try:
            conn = Database.get_connection()
            personaje = conn.execute(
                "SELECT * FROM personajes WHERE id = ?",
                (personaje_id,)
            ).fetchone()
            return personaje
        except sqlite3.Error as e:
            print(f"Error al obtener el personaje {personaje_id}: {e}")
            return None
        finally:
            if conn:
                conn.close()

    @staticmethod
    def crear(datos):
        conn = None
        try:
            conn = Database.get_connection()
            conn.execute("""
                INSERT INTO personajes (
                    nombre_clave, alias_operativo, nombre_civil, ocupacion, division,
                    pais_origen, idioma, descripcion_breve, rasgos_personalidad,
                    historia_resumida, pasado_urente, perfil_resiliencia,
                    intervencion_tecnologica, relacion_director, relacion_reva,
                    rol_tactico, ano_nacimiento, mes_alta, ano_alta, estado_psicologico, estado
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, datos)
            conn.commit()
            return True
        except sqlite3.Error as e:
            if conn:
                conn.rollback() # Deshace cualquier cambio a medias si hay error
            print(f"Error al crear el personaje: {e}")
            return False
        finally:
            if conn:
                conn.close()

    @staticmethod
    def actualizar(personaje_id, datos):
        conn = None
        try:
            conn = Database.get_connection()
            conn.execute("""
                UPDATE personajes
                SET nombre_clave = ?, alias_operativo = ?, nombre_civil = ?, ocupacion = ?, division = ?,
                    pais_origen = ?, idioma = ?, descripcion_breve = ?, rasgos_personalidad = ?,
                    historia_resumida = ?, pasado_urente = ?, perfil_resiliencia = ?,
                    intervencion_tecnologica = ?, relacion_director = ?, relacion_reva = ?,
                    rol_tactico = ?, ano_nacimiento = ?, mes_alta = ?, ano_alta = ?, estado_psicologico = ?, estado = ?
                WHERE id = ?
            """, datos + (personaje_id,))
            conn.commit()
            return True
        except sqlite3.Error as e:
            if conn:
                conn.rollback()
            print(f"Error al actualizar el personaje {personaje_id}: {e}")
            return False
        finally:
            if conn:
                conn.close()

    @staticmethod
    def eliminar(personaje_id):
        conn = None
        try:
            conn = Database.get_connection()
            conn.execute("DELETE FROM personajes WHERE id = ?", (personaje_id,))
            conn.commit()
            return True
        except sqlite3.Error as e:
            if conn:
                conn.rollback()
            print(f"Error al eliminar el personaje {personaje_id}: {e}")
            return False
        finally:
            if conn:
                conn.close()

    @staticmethod
    def obtener_tiempo_universo():
        conn = Database.get_connection()
        ano_row = conn.execute("SELECT valor FROM configuracion WHERE clave = 'ano_actual'").fetchone()
        mes_row = conn.execute("SELECT valor FROM configuracion WHERE clave = 'mes_actual'").fetchone()
        
        # Por si la tabla aún no tiene los valores, evitamos que se caiga
        ano = ano_row['valor'] if ano_row else 2040
        mes = mes_row['valor'] if mes_row else 1
        
        conn.close()
        return ano, mes

    @staticmethod
    def avanzar_calendario_universo():
        import random
        conn = Database.get_connection()
        
        # 1. Obtener tiempo actual
        ano = conn.execute("SELECT valor FROM configuracion WHERE clave = 'ano_actual'").fetchone()['valor']
        mes = conn.execute("SELECT valor FROM configuracion WHERE clave = 'mes_actual'").fetchone()['valor']
        
        # 2. Avanzar 1 mes
        mes += 1
        if mes > 12:
            mes = 1
            ano += 1
            
        conn.execute("UPDATE configuracion SET valor = ? WHERE clave = 'mes_actual'", (mes,))
        conn.execute("UPDATE configuracion SET valor = ? WHERE clave = 'ano_actual'", (ano,))
        
        # 3. Alertas de recuperación
        agentes_a_recuperar = conn.execute("""
            SELECT id, nombre_clave FROM personajes 
            WHERE estado IN ('En Recuperación', 'Desplegado') 
              AND (ano_alta < ? OR (ano_alta = ? AND mes_alta <= ?))
        """, (ano, ano, mes)).fetchall()
        
        estados_psicologicos_post_lesion = [
            "Estable", "Estrés postraumático leve", "Ansiedad de combate", 
            "Exceso de confianza", "Paranoia de campo", "Insomnio severo"
        ]
        
        reporte_cambios = []
        for agente in agentes_a_recuperar:
            nuevo_estado_psico = random.choice(estados_psicologicos_post_lesion)
            conn.execute("""
                UPDATE personajes 
                SET estado = 'Disponible', 
                    estado_psicologico = ?,
                    mes_alta = NULL, 
                    ano_alta = NULL 
                WHERE id = ?
            """, (nuevo_estado_psico, agente['id']))
            # Corregido el nombre de la variable de reporte_changes a reporte_cambios
            reporte_cambios.append(f"{agente['nombre_clave']} se ha recuperado (Psique: {nuevo_estado_psico})")
            
        conn.commit()
        conn.close()
        return ano, mes, reporte_cambios