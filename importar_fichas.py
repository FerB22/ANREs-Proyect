import os
import re
import yaml
from models import Personaje

CARPETA_FICHAS = r"C:\Users\barra\OneDrive\Documentos\ANRE\Fichas-de-Personaje"


def extraer_seccion(texto, titulo):
    patron = rf"## {titulo}\n(.+?)(?=\n## |\Z)"
    match = re.search(patron, texto, re.DOTALL)
    return match.group(1).strip() if match else ""


def procesar_archivo(ruta_completa):
    with open(ruta_completa, "r", encoding="utf-8") as f:
        contenido = f.read()

    # Separar frontmatter YAML del resto del markdown
    partes = contenido.split("---")
    frontmatter = yaml.safe_load(partes[1])
    cuerpo = "---".join(partes[2:])

    nombre = extraer_seccion(cuerpo, "Nombre")
    descripcion = extraer_seccion(cuerpo, "Descripcion breve")
    rasgos = extraer_seccion(cuerpo, "Rasgos de personalidad")
    historia = extraer_seccion(cuerpo, "Historia resumida")

    division = frontmatter.get("division", "Sin división").replace("División ", "")
    ocupacion = frontmatter.get("ocupacion", "Sin ocupación")
    pais = frontmatter.get("pais", "Desconocido")
    idioma = frontmatter.get("idioma", "Desconocido")

    # Extraemos el año de nacimiento del YAML, o le damos el año 2000 por defecto
    ano_nacimiento = frontmatter.get("ano_nacimiento", 2000)

    datos_personaje = (
        nombre,                          # nombre_clave
        "",                               # alias_operativo
        nombre,                           # nombre_civil
        ocupacion,                        # ocupacion
        division,                         # division
        pais,                             # pais_origen
        idioma,                           # idioma
        descripcion,                      # descripcion_breve
        rasgos,                           # rasgos_personalidad
        historia,                         # historia_resumida
        "Sin registrar.",                 # pasado_urente
        "Evaluación pendiente.",          # perfil_resiliencia
        "Implantes estándar.",            # intervencion_tecnologica
        "Sin registrar.",                 # relacion_director
        "Sin registrar.",                 # relacion_reva
        ocupacion,                        # rol_tactico
        ano_nacimiento,                   # ano_nacimiento (NUEVO)
        None,                             # mes_alta (NUEVO)
        None,                             # ano_alta (NUEVO)
        "Estable",                        # estado_psicologico (NUEVO)
        "Disponible"                      # estado (NUEVO ESTADO POR DEFECTO)
    )

    return datos_personaje


def main():
    Personaje.crear_tabla()
    exitos = 0
    errores = 0

    archivos = [f for f in os.listdir(CARPETA_FICHAS) if f.endswith(".md")]
    print(f"Encontrados {len(archivos)} archivos .md")

    for nombre_archivo in archivos:
        ruta_completa = os.path.join(CARPETA_FICHAS, nombre_archivo)
        try:
            datos = procesar_archivo(ruta_completa)
            if Personaje.crear(datos):
                exitos += 1
            else:
                errores += 1
                print(f"No se pudo insertar: {nombre_archivo}")
        except Exception as e:
            errores += 1
            print(f"Error procesando {nombre_archivo}: {e}")

    print(f"\nProceso terminado. Insertados: {exitos}. Errores: {errores}.")


if __name__ == "__main__":
    main()