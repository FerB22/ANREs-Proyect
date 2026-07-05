from flask import Flask, render_template, request, redirect, url_for, flash
from models import Personaje
import os
import math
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
            request.form.get("estado", "Activo")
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
            request.form.get("estado", "Activo")
        )

        Personaje.actualizar(personaje_id, datos)
        flash("Personaje actualizado con éxito.", "success")
        return redirect(url_for("ver_personaje", personaje_id=personaje_id))

    return render_template("personajes_form.html", personaje=personaje)

@app.route("/personajes/<int:personaje_id>/eliminar", methods=["POST"])
def eliminar_personaje(personaje_id):
    Personaje.eliminar(personaje_id)
    flash("Personaje eliminado.", "success")
    return redirect(url_for("listar_personajes"))

if __name__ == "__main__":
    app.run(debug=True)