from flask import Flask, render_template, request, redirect, url_for, flash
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

# Esto comparte el tiempo del universo automáticamente con TODOS los HTMLs
@app.context_processor
def inyectar_tiempo_universo():
    try:
        ano, mes = Personaje.obtener_tiempo_universo()
        meses_texto = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
                       "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
        return {
            "ano_actual": ano,
            "mes_actual": mes,
            "mes_texto_actual": meses_texto[mes - 1]
        }
    except Exception:
        return {"ano_actual": 2040, "mes_actual": 1, "mes_texto_actual": "Enero"}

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
            request.form.get("ano_nacimiento", 2000),
            request.form.get("mes_alta", None),
            request.form.get("ano_alta", None),
            request.form.get("estado_psicologico", "Estable"),
            request.form.get("estado", "Disponible")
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
            request.form.get("ano_nacimiento", 2000),
            request.form.get("mes_alta", None),
            request.form.get("ano_alta", None),
            request.form.get("estado_psicologico", "Estable"),
            request.form.get("estado", "Disponible")
        )

        Personaje.actualizar(personaje_id, datos)
        flash("Personaje actualizado con éxito.", "success")
        return redirect(url_for("ver_personaje", personaje_id=personaje_id))

    return render_template("personajes_form.html", personaje=personaje)

@app.route("/universo/avanzar", methods=["POST"])
def avanzar_tiempo_universo():
    ano, mes, reportes = Personaje.avanzar_calendario_universo()

    flash(f"El tiempo ha avanzado. Nueva fecha: {mes}/{ano}.", "success")
    for reporte in reportes:
        flash(reporte, "info")

    return redirect(request.referrer or url_for("index"))

@app.route('/generar_equipo')
def generar_equipo():
    from models import Database
    
    conn = Database.get_connection()
    # Añadimos 'WHERE estado = "Activo"' para filtrar desde la base de datos
    # En app.py
    agentes_db = conn.execute(
        "SELECT id, nombre_clave, alias_operativo, ocupacion, division, pais_origen, estado, rol_tactico "
        "FROM personajes WHERE estado = 'Disponible'"
    ).fetchall()
    conn.close()
    
    cantidad_disponible = len(agentes_db)
    
    # Ajustamos el mensaje por si no hay agentes disponibles que cumplan la condición
    if cantidad_disponible == 0:
        flash("No hay personajes activos registrados en la base de datos de A.N.R.E.", "warning")
        return render_template('equipo_generado.html', equipo=[])
    
    cantidad_a_desplegar = min(5, cantidad_disponible)
    seleccionados = random.sample(agentes_db, cantidad_a_desplegar)
    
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

@app.route("/personajes/<int:personaje_id>/eliminar", methods=["POST"])
def eliminar_personaje(personaje_id):
    Personaje.eliminar(personaje_id)
    flash("Personaje eliminado.", "success")
    return redirect(url_for("listar_personajes"))

if __name__ == "__main__":
    app.run(debug=True)