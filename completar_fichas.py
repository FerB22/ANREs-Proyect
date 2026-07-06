import random
from models import Personaje

# --- ALIAS Y ESTADO ---

ALIAS_BASE = [
    "Sombra", "Fantasma", "Centinela", "Cuervo", "Lobo", "Halcón",
    "Espectro", "Guardián", "Nómada", "Vórtice", "Eclipse", "Custodio",
    "Ceniza", "Relámpago", "Serpiente", "Tormenta", "Silencio", "Vigía",
    "Nébula", "Escarcha", "Onix", "Grafito", "Bruma", "Ancla",
    "Marea", "Espina", "Filo", "Cripta", "Vestigio", "Umbral",
]

ESTADOS = [
    "Disponible", "Disponible", "Disponible", "Disponible", "Disponible",
    "Desplegado", "En Recuperación", "Inactivo", "Retirado"
]

# --- PASADO URGENTE: contexto + consecuencia ---

PU_CONTEXTO = [
    "Perdió a un familiar cercano en un ataque atribuido a células extremistas",
    "Fue testigo directo de un atentado en su ciudad natal",
    "Sobrevivió a un secuestro que se prolongó por semanas",
    "Ocultó su verdadera identidad durante años antes de ser reclutado",
    "Su familia fue reubicada bajo protección tras una filtración de datos",
    "Rompió contacto con su país de origen tras un incidente clasificado",
    "Fue el único superviviente de una operación fallida",
    "Vivió bajo una identidad falsa antes de integrarse a la agencia",
    "Escapó de una red de tráfico de tecnología militar",
    "Presenció la desaparición de un mentor en el campo",
    "Fue traicionado por un compañero durante una extracción",
    "Su ciudad natal fue evacuada tras un incidente con armas no convencionales",
    "Fue reclutado directamente desde una prisión militar",
    "Sufrió amnesia parcial tras una misión mal documentada",
    "Su mentor fue ejecutado por filtrar secretos a una potencia extranjera",
]

PU_CONSECUENCIA = [
    "lo que marcó por completo su decisión de unirse a A.N.R.E.",
    "y desde entonces evita hablar del tema con sus compañeros.",
    "dejándole secuelas psicológicas que aún se evalúan periódicamente.",
    "situación que la agencia mantiene bajo estricta confidencialidad.",
    "hecho que explica su comportamiento reservado en el día a día.",
    "y desde entonces desconfía profundamente del Comando Central.",
    "lo que reforzó su lealtad incondicional hacia su unidad actual.",
    "generando un historial psicológico que se revisa cada seis meses.",
    "aunque nunca ha buscado tratamiento psicológico formal.",
    "lo que despertó el interés de reclutadores de la agencia.",
    "y desde entonces mantiene contacto mínimo con su familia.",
    "situación que sigue apareciendo en sus evaluaciones anuales.",
]

# --- PERFIL DE RESILIENCIA: contexto + consecuencia ---

PR_CONTEXTO = [
    "Muestra un alto nivel de tolerancia al estrés en el campo",
    "Presenta señales de fatiga acumulada tras misiones consecutivas",
    "Ha desarrollado mecanismos de compartimentación emocional",
    "Su recuperación tras eventos traumáticos es notablemente lenta",
    "Mantiene el control emocional incluso ante pérdidas humanas",
    "Su historial clínico muestra fluctuaciones emocionales frecuentes",
    "Opera con normalidad incluso tras fallos operativos graves",
    "Su capacidad de disociación funcional es superior al promedio",
    "Ha rechazado en más de una ocasión el acompañamiento psicológico",
    "Su rendimiento decae notablemente en misiones de larga duración",
    "Mantiene rutinas estrictas de descompresión post-misión",
    "Su umbral de tolerancia al dolor es superior al promedio evaluado",
]

PR_CONSECUENCIA = [
    "por lo que es referente en entrenamientos psicológicos internos.",
    "razón por la cual permanece bajo observación clínica constante.",
    "lo que ha llamado la atención del equipo médico de Bio-Cyber.",
    "situación documentada en su última evaluación de riesgo.",
    "aunque no representa un impedimento para el servicio activo.",
    "lo que ha generado recomendaciones de reasignación temporal.",
    "hecho que refuerza su valor como activo de campo.",
    "pese a las advertencias reiteradas del equipo psicológico.",
    "sin que esto haya afectado su desempeño operativo hasta ahora.",
    "lo que preocupa a sus superiores directos en la división.",
]

# --- INTERVENCIÓN TECNOLÓGICA: tipo + motivo ---

IT_TIPO = [
    "Implantes estándar de comunicación y localización táctica",
    "Aumento ocular para visión nocturna y análisis biométrico",
    "Prótesis reforzada en extremidad",
    "Interfaz neuronal básica de sincronización táctica",
    "Exoesqueleto ligero de soporte físico",
    "Filtro respiratorio subcutáneo",
    "Sistema de amortiguación ósea",
    "Implante coclear para comunicación encriptada",
    "Piel sintética de refuerzo",
    "Regulador cardíaco artificial",
    "Lente retiniana con overlay de datos tácticos",
    "Placa craneal de refuerzo",
    "Sensor biométrico interno",
    "Sin intervenciones mayores registradas",
]

IT_MOTIVO = [
    "instalado tras una lesión sufrida en el campo.",
    "utilizado de forma rutinaria en operaciones de alto riesgo.",
    "incorporado durante su formación inicial en Bio-Cyber.",
    "instalado como parte de un programa experimental aún en evaluación.",
    "mantenido bajo revisión técnica constante por posibles fallos.",
    "adoptado tras recomendación médica posterior a una misión crítica.",
    "considerado esencial para su rol táctico actual.",
    "que se mantiene en observación por posibles efectos secundarios.",
    "que rechaza actualizar por decisión personal.",
    "instalado de forma preventiva antes de su primer despliegue activo.",
]

# --- RELACIÓN CON DIRECTOR: tono + detalle ---

RD_TONO = [
    "Relación de confianza profesional",
    "Vínculo marcado por tensión latente",
    "Trato distante, basado estrictamente en protocolo",
    "Relación cercana, casi de mentoría",
    "Vínculo deteriorado tras un desacuerdo pasado",
    "Comunicación limitada, canalizada por intermediarios",
    "Relación cordial pero hermética",
    "Vínculo de alta confianza operativa",
]

RD_DETALLE = [
    "sin mayor cercanía personal fuera del ámbito operativo.",
    "tras decisiones tácticas cuestionadas en el pasado.",
    "que se ha mantenido estable durante los últimos años.",
    "reforzada después de resultados sobresalientes en el campo.",
    "que sigue afectando la dinámica de la unidad.",
    "documentada en más de un informe interno reciente.",
    "pese a la reticencia inicial de ambas partes.",
    "que lo posiciona como posible sucesor operativo.",
]

# --- RELACIÓN CON REVA: tono + detalle ---

RR_TONO = [
    "Contacto mínimo, limitado a reportes operativos",
    "Relación cordial aunque hermética",
    "Vínculo de colaboración frecuente",
    "Relación tensa por diferencias de criterio",
    "Vínculo estrictamente técnico",
    "Comunicación directa y constante",
    "Relación marcada por desconfianza mutua",
]

RR_DETALLE = [
    "sin incidentes relevantes registrados hasta la fecha.",
    "con resultados destacados en operaciones conjuntas.",
    "que ha generado fricciones documentadas en el pasado.",
    "reforzada tras resultados consistentes en el campo.",
    "bajo revisión constante por parte del sistema.",
    "que se mantiene estable pese a discrepancias ocasionales.",
    "señalada como prioritaria para monitoreo continuo.",
]


def generar_alias(nombre_clave):
    base = nombre_clave.split('-')[0] if '-' in nombre_clave else nombre_clave.split(' ')[0]
    return f"{random.choice(ALIAS_BASE)}-{base}"


def generar_pasado_urente():
    return f"{random.choice(PU_CONTEXTO)}, {random.choice(PU_CONSECUENCIA)}"


def generar_perfil_resiliencia():
    return f"{random.choice(PR_CONTEXTO)}, {random.choice(PR_CONSECUENCIA)}"


def generar_intervencion_tecnologica():
    return f"{random.choice(IT_TIPO)}, {random.choice(IT_MOTIVO)}"


def generar_relacion_director():
    return f"{random.choice(RD_TONO)}, {random.choice(RD_DETALLE)}"


def generar_relacion_reva():
    return f"{random.choice(RR_TONO)}, {random.choice(RR_DETALLE)}"


def completar_personaje(personaje):
    nombre_clave = personaje["nombre_clave"]

    alias_operativo = personaje["alias_operativo"] or generar_alias(nombre_clave)
    nombre_civil = personaje["nombre_civil"] or nombre_clave
    estado = random.choice(ESTADOS)

    pasado_urente = generar_pasado_urente()
    perfil_resiliencia = generar_perfil_resiliencia()
    intervencion_tecnologica = generar_intervencion_tecnologica()
    relacion_director = generar_relacion_director()
    relacion_reva = generar_relacion_reva()

    # --- NUEVA LÓGICA DE TIEMPO Y RECUPERACIÓN ---
    mes_alta = None
    ano_alta = None
    
    # Si el azar decidió que están fuera de la base, les damos un tiempo de retorno
    if estado in ["En Recuperación", "Desplegado"]:
        mes_alta = random.randint(1, 12)
        ano_alta = random.choice([2040, 2041]) # Asumiendo 2040 como tu año actual
        
    # Conservamos el año de nacimiento (o le damos uno aleatorio si estaba vacío)
    ano_nacimiento = personaje["ano_nacimiento"] if personaje["ano_nacimiento"] else random.randint(1985, 2015)
    
    # Conservamos el estado psicológico
    estado_psico = personaje["estado_psicologico"] if personaje["estado_psicologico"] else "Estable"

    datos_actualizados = (
        personaje["nombre_clave"],
        alias_operativo,
        nombre_civil,
        personaje["ocupacion"],
        personaje["division"],
        personaje["pais_origen"],
        personaje["idioma"],
        personaje["descripcion_breve"],
        personaje["rasgos_personalidad"],
        personaje["historia_resumida"],
        pasado_urente,
        perfil_resiliencia,
        intervencion_tecnologica,
        relacion_director,
        relacion_reva,
        personaje["rol_tactico"],
        ano_nacimiento,         # NUEVO
        mes_alta,               # NUEVO
        ano_alta,               # NUEVO
        estado_psico,           # NUEVO
        estado                  # ACTUALIZADO
    )

    return datos_actualizados


def main():
    personajes = Personaje.obtener_todos()
    print(f"Encontrados {len(personajes)} personajes en la base de datos.")

    actualizados = 0
    errores = 0

    for personaje in personajes:
        try:
            datos = completar_personaje(personaje)
            Personaje.actualizar(personaje["id"], datos)
            actualizados += 1
        except Exception as e:
            errores += 1
            print(f"Error actualizando id {personaje['id']}: {e}")

    print(f"\nProceso terminado. Actualizados: {actualizados}. Errores: {errores}.")


if __name__ == "__main__":
    main()