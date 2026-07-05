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
                    estado TEXT DEFAULT 'Activo'
                )
            """)
            conn.commit()
        except sqlite3.Error as e:
            print(f"Error crítico al crear la tabla personajes: {e}")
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
                    rol_tactico, estado
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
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
                    rol_tactico = ?, estado = ?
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