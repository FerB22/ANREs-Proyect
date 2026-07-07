from flask import Flask, render_template, request, redirect, url_for, flash, session
from models import Personaje
from models import Database
import os
import math
import random
from dotenv import load_dotenv

# Esto busca el archivo .env y carga sus variables en el sistema
load_dotenv()

app = Flask(__name__)

# Lee la clave desde el entorno. Si por algún error no existe el .env,
# usa una clave de respaldo para no romper la app en desarrollo.
app.secret_key = os.environ.get("SECRET_KEY", "clave-insegura-de-respaldo")

# Lista fija de los 88 países usados en generar_fichas_anre.py
PAISES_ANRE = sorted([
    "Alemania", "Argelia", "Argentina", "Australia", "Austria", "Azerbaiyán",
    "Bangladesh", "Brasil", "Bulgaria", "Chile", "China", "Chipre", "Colombia",
    "Corea del Sur", "Croacia", "Dinamarca", "Egipto", "Emiratos Árabes",
    "Eslovaquia", "España", "Estados Unidos", "Etiopía", "Finlandia", "Francia",
    "Ghana", "Grecia", "India", "Iraq", "Irlanda", "Irán", "Islandia", "Israel",
    "Italia", "Japón", "Jordania", "Kazajistán", "Kenia", "Líbano", "Malí",
    "Marruecos", "México", "Nigeria", "Noruega", "Nueva Zelanda", "Omán",
    "Pakistán", "Países Bajos", "Perú", "Polonia", "Portugal", "República Checa",
    "República Dominicana", "Rumania", "Rusia", "Senegal", "Serbia", "Somalia",
    "Sudáfrica", "Sudán", "Suecia", "Suiza", "Tanzania", "Turquía", "Ucrania",
    "Uzbekistán", "Reino Unido", "Desconocido"
])

@app.before_request
def preparar_base_datos():
    Personaje.crear_tabla()

# Modificamos el inyector para que pase la variable 'ultimo_salto' a la plantilla
@app.context_processor
def inyectar_reloj_universo():
    conn = Database.get_connection()
    try:
        ano = conn.execute("SELECT valor FROM configuracion WHERE clave = 'ano_actual'").fetchone()["valor"]
        semana = conn.execute("SELECT valor FROM configuracion WHERE clave = 'semana_global'").fetchone()["valor"]
        ultimo_salto = session.get("ultimo_salto", 1)
        return {
            "ano_universo": int(ano),
            "semana_universo": int(semana),
            "ano_actual": int(ano),
            "semana_actual": int(semana),
            "ultimo_salto": int(ultimo_salto)
        }
    except Exception:
        return {"ano_universo": 2026, "semana_universo": 1, "ano_actual": 2026, "semana_actual": 1, "ultimo_salto": 1}
    finally:
        conn.close()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/personajes")
def listar_personajes():
    busqueda = request.args.get("q", "")
    division = request.args.get("division", "")
    estado = request.args.get("estado", "")
    pais = request.args.get("pais", "") # Capturamos el país
    pagina = request.args.get("pagina", 1, type=int)
    por_pagina = 12

    # Pasamos el país a las consultas
    personajes = Personaje.obtener_filtrados_paginados(busqueda, division, estado, pais, pagina, por_pagina)
    total_personajes = Personaje.contar_filtrados(busqueda, division, estado, pais)

    total_paginas = math.ceil(total_personajes / por_pagina) if total_personajes > 0 else 1

    return render_template(
        "personajes_list.html",
        personajes=personajes,
        busqueda=busqueda,
        division=division,
        estado=estado,
        pais=pais,
        pagina=pagina,
        total_paginas=total_paginas,
        paises=PAISES_ANRE
    )

@app.route("/personajes/nuevo", methods=["GET", "POST"])
def crear_personaje():
    if request.method == "POST":
        estado_form = request.form.get("estado", "Disponible")
        semana_alta_input = request.form.get("semana_alta")

        # Filtro a prueba de errores de texto: solo buscamos "Recuperac"
        if "Recuperac" in estado_form:
            if semana_alta_input:
                semana_alta = int(semana_alta_input)
            else:
                # Si olvidaste poner el número, calcula 4 semanas por defecto
                conn_tmp = Database.get_connection()
                semana_actual = int(conn_tmp.execute("SELECT valor FROM configuracion WHERE clave = 'semana_global'").fetchone()["valor"])
                conn_tmp.close()
                semana_alta = semana_actual + 4
        else:
            semana_alta = None

        datos = (
            request.form["nombre_clave"],
            request.form.get("alias_operativo", ""),
            request.form.get("nombre_civil", ""),
            request.form["ocupacion"],
            request.form["division"],
            request.form.get("pais_origen", ""),
            request.form.get("idioma", ""),
            request.form.get("descripcion_breve", ""),
            request.form.get("rasgos_personalidad", ""),
            request.form.get("historia_resumida", ""),
            request.form.get("pasado_urente", ""),
            request.form.get("perfil_resiliencia", ""),
            request.form.get("intervencion_tecnologica", ""),
            request.form.get("relacion_director", ""),
            request.form.get("relacion_reva", ""),
            request.form.get("rol_tactico", ""),
            int(request.form.get("ano_nacimiento", 2000)),
            semana_alta,
            request.form.get("secuela_psicologica", "Estable"),
            estado_form
        )

        Personaje.crear(datos)
        flash("Personaje creado con éxito.", "success")
        return redirect(url_for("listar_personajes"))

    return render_template("personajes_form.html", personaje=None)

@app.route("/personajes/<int:personaje_id>")
def ver_personaje(personaje_id):
    personaje = Personaje.obtener_por_id(personaje_id)

    if personaje is None:
        flash("Personaje no encontrado.", "error")
        return redirect(url_for("listar_personajes"))

    return render_template("personajes_detail.html", personaje=personaje)

@app.route("/personajes/<int:personaje_id>/editar", methods=["GET", "POST"])
def editar_personaje(personaje_id):
    personaje = Personaje.obtener_por_id(personaje_id)

    if personaje is None:
        flash("Personaje no encontrado.", "error")
        return redirect(url_for("listar_personajes"))

    if request.method == "POST":
        estado_form = request.form.get("estado", "Disponible")
        semana_alta_input = request.form.get("semana_alta")

        if "Recuperac" in estado_form:
            if semana_alta_input:
                semana_alta = int(semana_alta_input)
            else:
                conn_tmp = Database.get_connection()
                semana_actual = int(conn_tmp.execute("SELECT valor FROM configuracion WHERE clave = 'semana_global'").fetchone()["valor"])
                conn_tmp.close()
                semana_alta = semana_actual + 4
        else:
            semana_alta = None

        datos = (
            request.form["nombre_clave"],
            request.form.get("alias_operativo", ""),
            request.form.get("nombre_civil", ""),
            request.form["ocupacion"],
            request.form["division"],
            request.form.get("pais_origen", ""),
            request.form.get("idioma", ""),
            request.form.get("descripcion_breve", ""),
            request.form.get("rasgos_personalidad", ""),
            request.form.get("historia_resumida", ""),
            request.form.get("pasado_urente", ""),
            request.form.get("perfil_resiliencia", ""),
            request.form.get("intervencion_tecnologica", ""),
            request.form.get("relacion_director", ""),
            request.form.get("relacion_reva", ""),
            request.form.get("rol_tactico", ""),
            int(request.form.get("ano_nacimiento", 2000)),
            semana_alta,
            request.form.get("secuela_psicologica", "Estable"),
            estado_form
        )

        Personaje.actualizar(personaje_id, datos)
        flash("Personaje actualizado con éxito.", "success")
        return redirect(url_for("ver_personaje", personaje_id=personaje_id))

    return render_template("personajes_form.html", personaje=personaje)

@app.route('/generar_equipo')
def generar_equipo():
    conn = Database.get_connection()
    agentes_db = conn.execute(
        "SELECT id, nombre_clave, alias_operativo, ocupacion, division, pais_origen, estado, rol_tactico "
        "FROM personajes WHERE estado = 'Disponible'"
    ).fetchall()
    conn.close()

    if len(agentes_db) == 0:
        flash("No hay personajes registrados y disponibles en la base de datos de A.N.R.E.", "warning")
        return render_template('equipo_generado.html', equipo=[])

    seleccionados = random.sample(agentes_db, min(5, len(agentes_db)))

    equipo = []
    for agente in seleccionados:
        equipo.append({
            "id": agente["id"],
            "nombre_clave": agente["nombre_clave"],
            "alias_operativo": agente["alias_operativo"],
            "ocupacion": agente["ocupacion"],
            "division": agente["division"],
            "pais_origen": agente["pais_origen"],
            "estado": agente["estado"]
        })

    return render_template('equipo_generado.html', equipo=equipo)

@app.route("/reset_tiempo_secreto", methods=["GET", "POST"])
def reset_tiempo_secreto():
    # Si el usuario presionó el botón (POST), ejecutamos el reset
    if request.method == "POST":
        conn = Database.get_connection()
        try:
            conn.execute("UPDATE configuracion SET valor = '2040' WHERE clave = 'ano_actual'")
            conn.execute("UPDATE configuracion SET valor = '1' WHERE clave = 'semana_global'")
            conn.commit()
            flash("Línea temporal reestablecida con éxito al año 2040.", "success")
        except Exception as e:
            flash(f"Error crítico en el reinicio de matriz: {e}", "error")
        finally:
            conn.close()
        
        # Después de resetear, lo enviamos al inicio
        return redirect(url_for("index"))
    
    # Si solo está entrando a la URL (GET), mostramos la pantalla de advertencia
    return render_template("reset_secreto.html")

@app.route("/personajes/<int:personaje_id>/eliminar", methods=["POST"])
def eliminar_personaje(personaje_id):
    Personaje.eliminar(personaje_id)
    flash("Personaje eliminado.", "success")
    return redirect(url_for("listar_personajes"))

@app.route("/avanzar_tiempo", methods=["POST"])
def avanzar_tiempo():
    # 1. Obtener la cantidad de semanas del formulario (panel superior)
    semanas_salto = int(request.form.get("semanas", 1))
    session["ultimo_salto"] = semanas_salto  # Guarda la elección del usuario

    conn = Database.get_connection()
    try:
        # 2. Leer el tiempo actual de la base de datos
        ano_actual = int(conn.execute("SELECT valor FROM configuracion WHERE clave = 'ano_actual'").fetchone()["valor"])
        semana_actual = int(conn.execute("SELECT valor FROM configuracion WHERE clave = 'semana_global'").fetchone()["valor"])

        # 3. Lógica para avanzar el calendario (Asumiendo 52 semanas por año)
        nueva_semana = semana_actual + semanas_salto
        nuevo_ano = ano_actual
        
        while nueva_semana > 52:
            nueva_semana -= 52
            nuevo_ano += 1

        # Actualizar la configuración global en la BD
        conn.execute("UPDATE configuracion SET valor = ? WHERE clave = 'ano_actual'", (str(nuevo_ano),))
        conn.execute("UPDATE configuracion SET valor = ? WHERE clave = 'semana_global'", (str(nueva_semana),))

        # 4. Dar de alta a los personajes que ya terminaron su recuperación
        # Validamos si la semana alta es menor o igual a la nueva, o si cambiamos de año.
        personajes_recuperacion = conn.execute("SELECT id, semana_alta FROM personajes WHERE estado = 'En Recuperación' AND semana_alta IS NOT NULL").fetchall()
        
        for p in personajes_recuperacion:
            # Recupera a los agentes si su número de semana_alta ya se alcanzó o si ya pasamos al siguiente año
            if p["semana_alta"] <= nueva_semana or nuevo_ano > ano_actual:
                conn.execute("""
                    UPDATE personajes 
                    SET estado = 'Disponible', semana_alta = NULL, secuela_psicologica = 'Estable' 
                    WHERE id = ?
                """, (p["id"],))

        conn.commit()
        flash(f"Salto temporal ejecutado: +{semanas_salto} semana(s). Ahora es el Año {nuevo_ano}, Semana {nueva_semana}.", "success")
    
    except Exception as e:
        flash(f"Error al avanzar el tiempo: {e}", "error")
    finally:
        conn.close()

    # Redirigir de vuelta a la página donde estaba el usuario (o al index si falla)
    return redirect(request.referrer or url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)