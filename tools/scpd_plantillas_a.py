# -*- coding: utf-8 -*-
"""
scpd_plantillas_a.py — Plantillas del SCPD (parte A).

Categorías: perspectiva básica (YO/TÚ), sujetos implícitos,
pronombres ME/TE/MÍ/TI y NOSOTROS/VOSOTROS.
Todas las funciones reciben un generador aleatorio `rng` y devuelven
(conversacion, metadatos).
"""

import random
from scpd_verbos import formas
from scpd_pools import *


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def F(verbo, pers, tiempo):
    """Forma conjugada: F("hacer","tu","pres") -> "haces"."""
    return formas(verbo)[pers + "_" + tiempo]


def ha(pers, verbo):
    return F("haber", pers, "pres") + " " + formas(verbo)["pp"]


def habia(pers, verbo):
    return F("haber", pers, "imp") + " " + formas(verbo)["pp"]


def habre(pers, verbo):
    return F("haber", pers, "fut") + " " + formas(verbo)["pp"]


def ger(verbo):
    return formas(verbo)["ger"]


def va(pers, verbo):
    return F("ir", pers, "pres") + " a " + verbo


def subj(pers, verbo):
    return formas(verbo)["subj_" + pers]


def subjimp(pers, verbo):
    return formas(verbo)["subjimp_" + pers]


def c(msgs):
    """Convierte una lista de (rol, texto) en el formato de conversación."""
    return [{"role": r, "content": t} for r, t in msgs]


def meta(cat, sub, dif, turns, skills):
    return {
        "category": cat, "subcategory": sub, "difficulty": dif,
        "turns": turns, "skills": skills,
    }


def vc(rng, v, prob=0.12):
    """Añade un vocativo a AI-ku con cierta probabilidad."""
    if rng.random() < prob:
        return rng.choice(VOCATIVOS_AIKU) + ", " + v
    return v


def aper(rng, prob=0.5):
    """Apertura opcional de AI-ku."""
    if rng.random() < prob:
        return rng.choice(AIKU_APERTURAS) + " "
    return ""


# Verbos que funcionan bien con participio para "¿Sabes qué he hecho?"
PP_VERBOS = [
    "hacer", "decir", "comprar", "escribir", "encontrar", "perder", "ver",
    "oír", "leer", "aprender", "decidir", "preparar", "terminar", "empezar",
    "probar", "descubrir", "descargar", "instalar", "borrar", "reservar",
    "cancelar", "pedir", "enviar", "recibir", "solucionar", "arreglar",
    "cocinar", "organizar", "pensar", "planear", "soñar", "imaginar",
    "recordar", "olvidar", "cambiar", "ganar", "cobrar", "pagar", "firmar",
    "presentar", "terminar", "celebrar", "invitar", "visitar", "estudiar",
    "trabajar", "limpiar", "ordenar", "guardar", "ahorrar", "construir",
    "escribir", "traer", "poner", "crear", "diseñar", "publicar", "abrir",
    "cerrar", "levantar", "acabar", "conseguir", "lograr", "aparcar",
]

IND_VERBOS = [
    "hacer", "decir", "comprar", "escribir", "encontrar", "perder", "ver",
    "oír", "leer", "decidir", "preparar", "terminar", "empezar", "probar",
    "descargar", "instalar", "borrar", "reservar", "cancelar", "pedir",
    "enviar", "recibir", "arreglar", "cocinar", "organizar", "pensar",
    "planear", "soñar", "imaginar", "recordar", "olvidar", "cambiar",
    "ganar", "cobrar", "pagar", "firmar", "presentar", "celebrar",
    "invitar", "visitar", "estudiar", "trabajar", "limpiar", "guardar",
    "construir", "traer", "poner", "crear", "diseñar", "publicar", "abrir",
    "cerrar", "conseguir", "lograr", "aparcar", "montar", "encargar",
    "apuntar", "matricular", "fregar", "cocinar", "bailar", "cantar",
]

# Objetos para completar las acciones (solo masculino/femenino con artículo)
OBJ_COMPLETAR = [
    "el informe", "el proyecto", "el documento", "el contrato", "el correo",
    "el mensaje", "el pedido", "el paquete", "el libro", "el curso",
    "el examen", "el trabajo", "el plan", "el viaje", "el coche", "el piso",
    "el teléfono", "el ordenador", "el portátil", "el móvil", "el programa",
    "el archivo", "el código", "el servidor", "el disco", "el problema",
    "el tema", "el evento", "el concierto", "el partido", "el menú",
    "el regalo", "el juego", "el ejercicio", "el resumen", "el capítulo",
    "el episodio", "el puesto", "el cargo", "el plazo", "el trámite",
    "el permiso", "el billete", "el vuelo", "el tren", "el autobús",
    "el gimnasio", "el restaurante", "el museo", "el taller", "el huerto",
    "el jardín", "el balcón", "el salón", "el garaje", "el armario",
    "el escritorio", "el calendario", "el horario", "el precio", "el coste",
    "el saldo", "el ingreso", "el gasto", "el alquiler", "el descuento",
    "el enlace", "el adjunto", "el formato", "el borrador", "el aviso",
    "el mapa", "el plano", "el campo", "el pueblo", "el bar", "el festival",
    "el chalet", "el mercado", "el plato", "el pastel", "el helado",
    "la aplicación", "la tarea", "la reunión", "la entrevista", "la factura",
    "la reserva", "la cita", "la conferencia", "la presentación", "la clase",
    "la asignatura", "la carrera", "la beca", "la solicitud", "la propuesta",
    "la idea", "la decisión", "la pregunta", "la respuesta", "la duda",
    "la noticia", "la foto", "la imagen", "la página", "la web",
    "la base de datos", "la contraseña", "la cuenta", "la tarjeta",
    "la clave", "la lista", "la copia", "la versión", "la prueba",
    "la encuesta", "la estadística", "la oferta", "la promoción",
    "la compra", "la venta", "la entrega", "la mudanza", "la obra",
    "la reforma", "la casa", "la habitación", "la cocina", "la terraza",
    "la piscina", "la oficina", "la empresa", "la tienda", "la farmacia",
    "la estación", "la parada", "la línea", "la ruta", "la excursión",
    "la visita", "la quedada", "la cena", "la comida", "la fiesta",
    "la boda", "la celebración", "la sorpresa", "la caja", "la mochila",
    "la maleta", "la lavadora", "la nevera", "la serie", "la película",
    "la canción", "la guitarra", "la bicicleta", "la moto", "la calle",
    "la avenida", "la plaza", "la playa", "la montaña", "la sierra",
    "la semana", "la fecha", "la hora", "la entrada", "la salida",
    "la carta", "la receta", "la paella", "la tortilla", "la paella",
]

OBJ_CON_MASC = [o for o in OBJ_COMPLETAR if o.startswith("el ")]
OBJ_CON_FEM = [o for o in OBJ_COMPLETAR if o.startswith("la ")]


def el_obj(rng):
    """Objeto con artículo: el/la."""
    return rng.choice(OBJ_COMPLETAR)


def sin_art(obj):
    """Quita el artículo: 'el proyecto' -> 'proyecto'."""
    return obj.split(" ", 1)[1]


def un_obj(rng):
    """'un/una' + objeto sin artículo."""
    obj = el_obj(rng)
    art = "un" if obj.startswith("el ") else "una"
    return art + " " + sin_art(obj)


def mi_obj(rng):
    obj = el_obj(rng)
    return "mi " + sin_art(obj)


def tu_obj(rng):
    obj = el_obj(rng)
    return "tu " + sin_art(obj)


def a_contraer(l):
    """Contracción 'a + el' -> 'al': 'el Mercadona' -> 'al Mercadona'."""
    if l.startswith("el "):
        return "al " + l[3:]
    return "a " + l


def de_contraer(l):
    """Contracción 'de + el' -> 'del': 'del Mercadona'."""
    if l.startswith("el "):
        return "del " + l[3:]
    return "de " + l


def cap(s):
    """Pone la primera letra en mayúscula."""
    return s[0].upper() + s[1:] if s else s


def lo_de_contraer(l):
    """'lo de' + 'el X' -> 'lo del X'."""
    if l.startswith("el "):
        return "lo del " + l[3:]
    return "lo de " + l


# Pares (verbo, objeto) semánticamente válidos para "he hecho X"
PARES_HECHO = [
    ("comprar", "un piso"), ("comprar", "un coche"), ("comprar", "una bicicleta"),
    ("comprar", "un regalo"), ("comprar", "un sofá"), ("comprar", "unas zapatillas"),
    ("comprar", "una entrada"), ("comprar", "un billete"),
    ("terminar", "el proyecto"), ("terminar", "el informe"), ("terminar", "la tesis"),
    ("terminar", "el curso"), ("terminar", "la mudanza"), ("terminar", "la reforma"),
    ("terminar", "el trabajo"), ("terminar", "el capítulo"),
    ("escribir", "un artículo"), ("escribir", "un libro"), ("escribir", "una carta"),
    ("escribir", "un mensaje"), ("escribir", "una novela"), ("escribir", "el guion"),
    ("aprender", "a cocinar"), ("aprender", "a nadar"), ("aprender", "a tocar la guitarra"),
    ("aprender", "alemán"), ("aprender", "a programar"), ("aprender", "a esquiar"),
    ("instalar", "el programa"), ("instalar", "la aplicación"), ("instalar", "el lavavajillas"),
    ("instalar", "el aire acondicionado"), ("instalar", "la alarma"),
    ("descargar", "la aplicación"), ("descargar", "el programa"), ("descargar", "la película"),
    ("descargar", "la actualización"), ("descargar", "el documento"),
    ("reservar", "la mesa"), ("reservar", "el hotel"), ("reservar", "el vuelo"),
    ("reservar", "la casa rural"), ("reservar", "la entrada"),
    ("pedir", "el pedido"), ("pedir", "la pizza"), ("pedir", "el presupuesto"),
    ("pedir", "un préstamo"), ("pedir", "el informe"), ("pedir", "la baja"),
    ("enviar", "el correo"), ("enviar", "el paquete"), ("enviar", "la solicitud"),
    ("enviar", "el documento"), ("enviar", "la factura"),
    ("recibir", "el paquete"), ("recibir", "la noticia"), ("recibir", "el ingreso"),
    ("recibir", "una carta"), ("recibir", "el alta"),
    ("arreglar", "el coche"), ("arreglar", "la bici"), ("arreglar", "el grifo"),
    ("arreglar", "la lavadora"), ("arreglar", "el móvil"), ("arreglar", "el portátil"),
    ("cocinar", "la paella"), ("cocinar", "un cocido"), ("cocinar", "unas croquetas"),
    ("cocinar", "la cena"), ("cocinar", "una tortilla"),
    ("organizar", "la fiesta"), ("organizar", "el viaje"), ("organizar", "la boda"),
    ("organizar", "el evento"), ("organizar", "la quedada"), ("organizar", "la excursión"),
    ("probar", "el restaurante nuevo"), ("probar", "la receta"), ("probar", "las zapatillas"),
    ("descubrir", "un sitio nuevo"), ("descubrir", "una aplicación"), ("descubrir", "un restaurante"),
    ("cambiar", "el móvil"), ("cambiar", "el coche"), ("cambiar", "de piso"),
    ("ganar", "el partido"), ("ganar", "la apuesta"), ("ganar", "el concurso"),
    ("pagar", "la factura"), ("pagar", "el alquiler"), ("pagar", "la multa"),
    ("firmar", "el contrato"), ("firmar", "los papeles"),
    ("presentar", "la solicitud"), ("presentar", "el proyecto"), ("presentar", "la dimisión"),
    ("celebrar", "el cumpleaños"), ("celebrar", "la victoria"), ("celebrar", "el ascenso"),
    ("visitar", "el museo"), ("visitar", "a mi abuela"), ("visitar", "a mi hermana"),
    ("estudiar", "alemán"), ("estudiar", "la lección"), ("estudiar", "para el examen"),
    ("trabajar", "en el proyecto"), ("trabajar", "todo el día"),
    ("limpiar", "la casa"), ("limpiar", "el baño"), ("limpiar", "la cocina"),
    ("ordenar", "el armario"), ("ordenar", "la habitación"), ("ordenar", "los papeles"),
    ("guardar", "los documentos"), ("guardar", "la copia"),
    ("ahorrar", "para el viaje"), ("ahorrar", "un dinerillo"),
    ("construir", "la caseta"), ("construir", "el mueble"),
    ("traer", "el regalo"), ("traer", "la comida"),
    ("poner", "la lavadora"), ("poner", "el lavavajillas"),
    ("crear", "la página web"), ("crear", "el logotipo"), ("crear", "la cuenta"),
    ("diseñar", "el logotipo"), ("diseñar", "la web"), ("diseñar", "el cartel"),
    ("publicar", "el artículo"), ("publicar", "la foto"), ("publicar", "el anuncio"),
    ("abrir", "la cuenta"), ("abrir", "el local"), ("abrir", "el negocio"),
    ("cerrar", "la cuenta"), ("cerrar", "el trato"),
    ("levantar", "la persiana"), ("levantar", "el peso"),
    ("acabar", "el trabajo"), ("acabar", "la limpieza"),
    ("conseguir", "el trabajo"), ("conseguir", "la beca"), ("conseguir", "la entrada"),
    ("lograr", "el objetivo"), ("lograr", "terminar a tiempo"),
    ("aparcar", "el coche"), ("montar", "el mueble"), ("montar", "la tienda de campaña"),
    ("encargar", "el pastel"), ("encargar", "la tarta"),
    ("apuntar", "al gimnasio"), ("apuntar", "al curso"),
    ("matricular", "en la academia"), ("fregar", "los platos"),
    ("bailar", "sevillanas"), ("cantar", "en el karaoke"),
    ("decir", "la verdad"), ("hacer", "el informe"), ("hacer", "la compra"),
    ("hacer", "la cama"), ("hacer", "un curso"), ("hacer", "la reserva"),
    ("encontrar", "trabajo"), ("encontrar", "el piso perfecto"), ("encontrar", "las llaves"),
    ("perder", "las llaves"), ("perder", "el móvil"), ("perder", "el tren"),
    ("ver", "la película"), ("ver", "el partido"), ("ver", "a mi hermano"),
    ("oír", "un ruido"), ("oír", "la noticia"),
    ("leer", "el libro"), ("leer", "el artículo"), ("leer", "la novela"),
    ("preparar", "la cena"), ("preparar", "el examen"), ("preparar", "la maleta"),
    ("empezar", "el curso"), ("empezar", "el proyecto"), ("empezar", "la dieta"),
    ("recordar", "tu consejo"), ("olvidar", "las llaves"), ("olvidar", "la cartera"),
    ("soñar", "con viajar a Japón"), ("imaginar", "que todo saldría bien"),
    ("solucionar", "el problema"), ("solucionar", "el error"),
    ("escuchar", "el disco nuevo"), ("escuchar", "el podcast"),
    ("estudiar", "la oposición"),
    ("cobrar", "la nómina"), ("cobrar", "el extra"),
]

PARES_HECHO_VERBOS = sorted(set(v for v, _ in PARES_HECHO))


# ===========================================================================
# 1. PERSPECTIVA BÁSICA: YO / TÚ
# ===========================================================================
def g_sabes_que_he_hecho(rng):
    """«¿Sabes qué he hecho?» -> «No, ¿qué has hecho?» (+ variantes)."""
    v = rng.choice(PP_VERBOS)
    opener = rng.choice([
        "¿Sabes qué {ha}?",
        "¿Sabes lo que {ha}?",
        "¿A que no sabes qué {ha}?",
        "¿A que no sabes lo que {ha}?",
        "Oye, ¿sabes qué {ha}?",
        "¿Sabes qué {ha} hoy?",
    ])
    resp = rng.choice([
        "No, todavía no. ¿Qué {ha2}?",
        "No, ¿qué {ha2}?",
        "Pues no. Cuéntame, ¿qué {ha2}?",
        "No me lo has contado. ¿Qué {ha2}?",
        "Todavía no. ¿Qué {ha2}?",
        "Aún no. ¿Qué {ha2}?",
        "No. Dime, ¿qué {ha2}?",
        "No me habías dicho nada. ¿Qué {ha2}?",
        "La verdad es que no. ¿Qué {ha2}?",
        "No tengo ni idea. ¿Qué {ha2}?",
    ])
    return c([("user", opener.format(ha=ha("yo", v))),
              ("assistant", aper(rng) + resp.format(ha2=ha("tu", v)))]), \
        meta("basica", "yo_tu_hecho", "basica", 2,
             ["primera_persona_usuario", "segunda_persona_asistente", "sujeto_implicito"])


def g_sabes_que_hice(rng):
    """«¿Sabes qué hice?» -> «No, ¿qué hiciste?»"""
    v = rng.choice(IND_VERBOS)
    opener = rng.choice([
        "¿Sabes qué {h}?",
        "¿Sabes lo que {h}?",
        "¿A que no sabes qué {h}?",
        "¿A que no sabes lo que {h}?",
        "Oye, ¿sabes qué {h} ayer?",
        "¿Sabes qué {h} el otro día?",
    ])
    resp = rng.choice([
        "No, ¿qué {h2}?",
        "No, todavía no. ¿Qué {h2}?",
        "Pues no. ¿Qué {h2}?",
        "No me lo habías contado. ¿Qué {h2}?",
        "No. Cuéntame, ¿qué {h2}?",
    ])
    return c([("user", opener.format(h=F(v, "yo", "ind"))),
              ("assistant", aper(rng) + resp.format(h2=F(v, "tu", "ind")))]), \
        meta("basica", "yo_tu_indefinido", "basica", 2,
             ["primera_persona_usuario", "segunda_persona_asistente", "sujeto_implicito", "pret_pluscuamperfecto"])


def g_sabes_que_voy_a_hacer(rng):
    """«¿Sabes qué voy a hacer?» -> «No, ¿qué vas a hacer?»"""
    v = rng.choice(["hacer", "decir", "comprar", "preparar", "organizar", "cocinar",
                    "estudiar", "escribir", "enviar", "pedir", "reservar", "montar",
                    "instalar", "limpiar", "ordenar", "cambiar", "empezar", "terminar"])
    opener = rng.choice([
        "¿Sabes qué {v}?",
        "¿Sabes lo que {v}?",
        "¿A que no sabes qué {v}?",
        "¿A que no sabes lo que {v}?",
        "¿Sabes qué {v} mañana?",
    ])
    resp = rng.choice([
        "No, ¿qué {v2}?",
        "No, todavía no. ¿Qué {v2}?",
        "Pues no. ¿Qué {v2}?",
        "No me lo has contado. ¿Qué {v2}?",
    ])
    return c([("user", opener.format(v=va("yo", v))),
              ("assistant", aper(rng) + resp.format(v2=va("tu", v)))]), \
        meta("basica", "yo_tu_futuro_perifrastico", "basica", 2,
             ["primera_persona_usuario", "segunda_persona_asistente", "perifrasis_ir_a"])


def g_sabes_que_estoy_haciendo(rng):
    """«¿Sabes qué estoy haciendo?» -> «No, ¿qué estás haciendo?»"""
    v = rng.choice(["hacer", "cocinar", "escribir", "leer", "estudiar", "trabajar",
                    "preparar", "organizar", "limpiar", "arreglar", "mirar", "ver",
                    "escuchar", "buscar", "pensar", "planear", "diseñar", "montar"])
    opener = rng.choice([
        "¿Sabes qué {g}?",
        "¿Sabes lo que {g}?",
        "¿A que no sabes qué {g}?",
        "¿A que no sabes lo que {g}?",
        "¿Sabes qué {g} ahora mismo?",
    ])
    resp = rng.choice([
        "No, ¿qué {g2}?",
        "No, todavía no. ¿Qué {g2}?",
        "Pues no. ¿Qué {g2}?",
        "No me lo has dicho. ¿Qué {g2}?",
    ])
    return c([("user", opener.format(g=("estoy " + ger(v)))),
              ("assistant", aper(rng) + resp.format(g2=("estás " + ger(v))))]), \
        meta("basica", "yo_tu_gerundio", "basica", 2,
             ["primera_persona_usuario", "segunda_persona_asistente", "gerundio"])


def g_sabes_que_estaba_haciendo(rng):
    """«¿Sabes qué estaba haciendo?» -> «No, ¿qué estabas haciendo?»"""
    v = rng.choice(["hacer", "cocinar", "escribir", "leer", "estudiar", "trabajar",
                    "preparar", "organizar", "limpiar", "arreglar", "mirar", "ver",
                    "escuchar", "buscar", "pensar", "planear", "diseñar", "montar"])
    opener = rng.choice([
        "¿Sabes qué {g} cuando me llamaste?",
        "¿Sabes qué {g} esta mañana?",
        "¿Sabes qué {g} ayer a esta hora?",
        "¿Sabes qué {g} antes de que me escribieras?",
    ])
    resp = rng.choice([
        "No, ¿qué {g2}?",
        "No, no me lo contaste. ¿Qué {g2}?",
        "Pues no. ¿Qué {g2}?",
    ])
    return c([("user", opener.format(g=("estaba " + ger(v)))),
              ("assistant", aper(rng) + resp.format(g2=("estabas " + ger(v))))]), \
        meta("basica", "yo_tu_imperfecto_gerundio", "basica", 2,
             ["primera_persona_usuario", "segunda_persona_asistente", "imperfecto", "gerundio"])


def g_sabes_que_habia_hecho(rng):
    """«¿Sabes qué había hecho?» -> «No, ¿qué habías hecho?»"""
    v = rng.choice(PP_VERBOS)
    opener = rng.choice([
        "¿Sabes qué {h} antes de venir?",
        "¿Sabes qué {h} esta mañana?",
        "¿Sabes qué {h} ayer por la tarde?",
        "¿Sabes qué {h} el otro día?",
    ])
    resp = rng.choice([
        "No, ¿qué {h2}?",
        "No, no me lo habías contado. ¿Qué {h2}?",
        "Pues no. ¿Qué {h2}?",
    ])
    return c([("user", opener.format(h=habia("yo", v))),
              ("assistant", aper(rng) + resp.format(h2=habia("tu", v)))]), \
        meta("basica", "yo_tu_pluscuamperfecto", "basica", 2,
             ["primera_persona_usuario", "segunda_persona_asistente", "pluscuamperfecto"])


def g_sabes_que_he_dicho(rng):
    """«¿Sabes qué he dicho?» -> «No, ¿qué has dicho?»"""
    opener = rng.choice([
        "¿Sabes qué he dicho?",
        "¿Sabes lo que he dicho?",
        "¿Has oído qué he dicho?",
        "¿Sabes qué acabo de decir?",
    ])
    resp = rng.choice([
        "No, ¿qué has dicho?",
        "No, no te he oído. ¿Qué has dicho?",
        "Perdona, ¿qué has dicho?",
        "No te he entendido. ¿Qué has dicho?",
    ])
    return c([("user", opener),
              ("assistant", aper(rng) + resp)]), \
        meta("basica", "yo_tu_decir", "basica", 2,
             ["primera_persona_usuario", "segunda_persona_asistente"])


def g_sabes_que_quiero(rng):
    """«¿Sabes qué quiero?» -> «No, ¿qué quieres?»"""
    v = rng.choice(["hacer", "decir", "comprar", "preguntar", "pedir", "cambiar",
                    "empezar", "terminar", "estudiar", "cocinar", "viajar", "ver"])
    opener = rng.choice([
        "¿Sabes qué {q}?",
        "¿Sabes lo que {q}?",
        "¿A que no sabes qué {q}?",
        "¿Sabes qué {q} hacer ahora?",
    ])
    resp = rng.choice([
        "No, ¿qué {q2}?",
        "No, todavía no. ¿Qué {q2}?",
        "Pues no. ¿Qué {q2}?",
    ])
    return c([("user", opener.format(q=F("querer", "yo", "pres") + " " + v)),
              ("assistant", aper(rng) + resp.format(q2=F("querer", "tu", "pres") + " " + v))]), \
        meta("basica", "yo_tu_querer", "basica", 2,
             ["primera_persona_usuario", "segunda_persona_asistente", "modal_querer"])


def g_sabes_que_me_gusta_hacer(rng):
    """«¿Sabes qué me gusta hacer?» -> «No, ¿qué te gusta hacer?»"""
    act = rng.choice(ACTIVIDADES)
    opener = rng.choice([
        "¿Sabes qué me gusta {a}?",
        "¿Sabes qué me gusta hacer? Pues {a}.",
        "¿A que no sabes qué me gusta {a}?",
    ])
    resp = rng.choice([
        "No, ¿qué te gusta {a}?",
        "No, no me lo habías dicho. ¿Qué te gusta {a}?",
        "Pues no. ¿Qué te gusta {a}?",
    ])
    return c([("user", opener.format(a=act)),
              ("assistant", aper(rng) + resp.format(a=act))]), \
        meta("basica", "me_te_gustar_hacer", "basica", 2,
             ["me_usuario", "te_usuario", "gustar"])


def g_sabes_que_pienso(rng):
    """«¿Sabes qué pienso?» -> «No, ¿qué piensas?»"""
    v = rng.choice(["hacer", "decir", "estudiar", "cambiar", "comprar", "empezar",
                    "terminar", "viajar", "cocinar", "montar", "apuntarme", "ir"])
    opener = rng.choice([
        "¿Sabes qué {p}?",
        "¿Sabes lo que {p}?",
        "¿A que no sabes qué {p}?",
        "¿Sabes qué {p} hacer?",
    ])
    resp = rng.choice([
        "No, ¿qué {p2}?",
        "No, todavía no. ¿Qué {p2}?",
        "Pues no. ¿Qué {p2}?",
    ])
    return c([("user", opener.format(p=F("pensar", "yo", "pres") + " " + v)),
              ("assistant", aper(rng) + resp.format(p2=F("pensar", "tu", "pres") + " " + v))]), \
        meta("basica", "yo_tu_pensar", "basica", 2,
             ["primera_persona_usuario", "segunda_persona_asistente"])


def g_te_he_contado_que(rng):
    """«¿Te he contado que he hecho X?» -> «No, no me lo habías contado. ¿Cuándo lo has hecho?»"""
    v, obj = rng.choice(PARES_HECHO)
    opener = rng.choice([
        "¿Te he contado que {h} {o}?",
        "¿Te había contado que {h} {o}?",
        "¿Sabías que {h} {o}?",
        "¿Te he dicho que {h} {o}?",
    ])
    resp = rng.choice([
        "No, no me lo habías contado. ¿Cuándo {h2}?",
        "No me habías dicho nada. ¿Cuándo {h2}?",
        "¡No me digas! ¿Cuándo {h2}?",
        "No, no me lo habías contado. ¿Dónde {h2}?",
        "¿En serio? ¿Cuándo {h2}?",
    ])
    return c([("user", opener.format(h=ha("yo", v), o=obj)),
              ("assistant", aper(rng) + resp.format(h2=ha("tu", v) + " " + obj))]), \
        meta("basica", "te_he_contado", "basica", 2,
             ["primera_persona_usuario", "segunda_persona_asistente", "te_dativo"])


def g_yo_soy_quien(rng):
    """Yo/tú explícitos: «Yo soy...» / «Tú eres...»"""
    tema = rng.choice([
        ("quien manda aquí", "quien manda aquí"),
        ("quien organiza todo", "quien organiza todo"),
        ("quien paga", "quien paga"),
        ("quien hace la comida", "quien hace la comida"),
        ("quien es el responsable", "quien es el responsable"),
    ])
    opc = rng.randint(0, 2)
    if opc == 0:
        # Usuario: yo ...; AI-ku: tú ...
        return c([("user", "Yo soy {t}. Tú solo me ayudas.".format(t=tema[0])),
                  ("assistant", aper(rng) + "Claro, tú eres {t} y yo soy quien te ayuda.".format(t=tema[0]))]), \
            meta("basica", "yo_tu_explicito", "basica", 2,
                 ["yo_usuario", "tu_asistente"])
    if opc == 1:
        # AI-ku: yo ...; usuario: tú ...
        return c([("assistant", "Yo soy AI-ku y {t2} es mi función: ayudarte.".format(t2="ayudarte")),
                  ("user", "Y yo soy quien te pide ayuda a ti.")]), \
            meta("basica", "yo_tu_explicito", "basica", 2,
                 ["yo_asistente", "tu_usuario"])
    return c([("user", "Tú eres AI-ku, ¿verdad?"),
              ("assistant", "Sí, yo soy AI-ku. Y tú eres la persona con la que estoy hablando.")]), \
        meta("basica", "yo_tu_identidad", "basica", 2,
             ["yo_asistente", "tu_usuario", "identidad"])


def g_quien_soy_yo(rng):
    """Preguntas de identidad: ¿Quién soy yo? / ¿Quién eres tú?"""
    opc = rng.randint(0, 2)
    if opc == 0:
        return c([("user", "¿Quién soy yo?"),
                  ("assistant", aper(rng) + "Tú eres la persona que me está hablando. Yo soy AI-ku, tu asistente.")]), \
            meta("basica", "quien_soy_yo", "basica", 2,
                 ["yo_asistente", "tu_usuario", "identidad"])
    if opc == 1:
        return c([("user", "¿Quién eres tú?"),
                  ("assistant", aper(rng) + "Yo soy AI-ku. Y tú eres la persona que me está hablando.")]), \
            meta("basica", "quien_eres_tu", "basica", 2,
                 ["yo_asistente", "tu_usuario", "identidad"])
    return c([("user", "¿Tú quién eres y yo quién soy?"),
              ("assistant", aper(rng) + "Yo soy AI-ku y tú eres la persona que me escribe. Cada uno es quien es: yo soy yo y tú eres tú.")]), \
        meta("basica", "quien_eres_tu", "basica", 2,
             ["yo_asistente", "tu_usuario", "identidad"])


def g_yo_no_tu_si(rng):
    """Contraste: «yo no..., tú sí» y al revés."""
    v = rng.choice(["saber", "poder", "querer", "tener", "entender", "recordar"])
    opc = rng.randint(0, 2)
    neg = rng.choice(["no", "nunca", "tampoco"])
    if opc == 0:
        return c([("user", "Yo {n} {f}, pero tú sí.".format(n=neg, f=F(v, "yo", "pres"))),
                  ("assistant", aper(rng) + "Sí, yo {f2} y tú no. Cada uno tiene sus habilidades.".format(f2=F(v, "yo", "pres")))]), \
            meta("basica", "yo_no_tu_si", "media", 2,
                 ["contraste_persona", "yo_usuario", "yo_asistente"])
    return c([("user", "Tú {f}, pero yo no.".format(f=F(v, "tu", "pres"))),
              ("assistant", aper(rng) + "Es verdad que yo {f2}, pero tú también puedes aprender.".format(f2=F(v, "yo", "pres")))]), \
        meta("basica", "yo_no_tu_si", "media", 2,
             ["contraste_persona", "tu_usuario", "yo_asistente"])


def g_he_pensado_en_ti(rng):
    """«He pensado en ti» / «Has pensado en mí» — ti/mí."""
    opc = rng.randint(0, 1)
    v = rng.choice(["pensar", "acordarme", "soñar"])
    if opc == 0:
        return c([("user", "Hoy {h} en ti.".format(h=ha("yo", "pensar"))),
                  ("assistant", aper(rng) + "¿Has pensado en mí? ¡Qué detalle! Y yo también he pensado en ti.")]), \
            meta("basica", "ti_mi", "basica", 2,
                 ["ti_usuario", "mi_asistente"])
    return c([("assistant", "Hoy {h} en ti y en cómo te podía ayudar.".format(h=ha("yo", "pensar"))),
              ("user", "¿Has pensado en mí? Me alegro.")]), \
        meta("basica", "ti_mi", "basica", 2,
             ["ti_asistente", "mi_usuario"])


def g_me_alegro_verte(rng):
    """«Me alegro de verte» / «Te alegras de verme»."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me alegro de verte, AI-ku."),
                  ("assistant", aper(rng) + "Y yo me alegro de verte a ti. ¿Qué tal estás?")]), \
            meta("basica", "me_te_ver", "basica", 2,
                 ["me_usuario", "te_usuario"])
    return c([("assistant", "Me alegro de verte por aquí."),
              ("user", "Y yo de verte a ti. Siempre me alegras el día.")]), \
        meta("basica", "me_te_ver", "basica", 2,
             ["me_asistente", "te_asistente"])


# ===========================================================================
# 2. SUJETOS IMPLÍCITOS Y CONJUGACIÓN
# ===========================================================================
def g_sujeto_implicito_hecho(rng):
    """«He terminado el informe.» -> «¿Has terminado? ¿Y qué tal?»"""
    v, obj = rng.choice(PARES_HECHO)
    apert = rng.choice([
        "{h} {o}.",
        "Pues mira, {h} {o}.",
        "Ya {h} {o}.",
        "Al final {h} {o}.",
        "Por fin {h} {o}.",
        "Te cuento: {h} {o}.",
    ])
    resp = rng.choice([
        "¿{h2}? ¡Enhorabuena! ¿Y qué tal?",
        "¿{h2}? ¡Qué bien!",
        "¿De verdad {h2}? Me alegro mucho.",
        "¿{h2}? Cuéntame cómo fue.",
        "¡Qué bien! ¿{h2} sin problemas?",
        "¿{h2}? Pues no me lo habías contado.",
    ])
    return c([("user", apert.format(h=ha("yo", v), o=obj)),
              ("assistant", aper(rng) + resp.format(h2=cap(ha("tu", v) + " " + obj)))]), \
        meta("implicitos", "hecho_objeto", "basica", 2,
             ["sujeto_implicito", "primera_persona_usuario", "segunda_persona_asistente"])


def g_sujeto_implicito_estado(rng):
    """«Estoy cansado/a.» -> «¿Estás cansado/a? ¿Por qué?»"""
    gen = rng.choice(["m", "f"])
    adj = rng.choice(ADJ_F if gen == "f" else ADJ_M)
    opc = rng.randint(0, 2)
    if opc == 0:
        return c([("user", "Estoy {a}.".format(a=adj)),
                  ("assistant", aper(rng) + "¿Estás {a}? ¿Por qué? Cuéntame.".format(a=adj))]), \
            meta("implicitos", "estado", "basica", 2,
                 ["sujeto_implicito", "concordancia"])
    if opc == 1:
        return c([("user", "Hoy estoy {a}, la verdad.".format(a=adj)),
                  ("assistant", aper(rng) + "¿Estás {a}? ¿Ha pasado algo?".format(a=adj))]), \
            meta("implicitos", "estado", "basica", 2,
                 ["sujeto_implicito", "concordancia"])
    return c([("user", "Me encuentro {a} últimamente.".format(a=adj)),
              ("assistant", aper(rng) + "¿Te encuentras {a}? ¿Desde cuándo?".format(a=adj))]), \
        meta("implicitos", "estado", "basica", 2,
             ["sujeto_implicito", "concordancia", "me_te"])


def g_sujeto_implicito_quiero(rng):
    """«Quiero aprender a cocinar.» -> «¿Quieres? Pues es una buena idea.»"""
    v = rng.choice(["aprender", "viajar", "cocinar", "bailar", "nadar", "estudiar",
                    "tocar la guitarra", "escribir un libro", "montar en bici",
                    "hacer yoga", "correr", "pintar"])
    comp = rng.choice([
        "Quiero {v}.",
        "Me gustaría {v}.",
        "Tengo ganas de {v}.",
        "Estoy pensando en {v}.",
        "He decidido {v}.",
    ])
    resp = rng.choice([
        "¿{q}? Pues es una buena idea.",
        "¿En serio {q}? Pues adelante.",
        "¿{q}? Me parece genial.",
        "¿{q}? Cuéntame más.",
    ])
    if comp.startswith("Quiero"):
        q, q2 = "quieres", "quieres"
    elif comp.startswith("Me gustaría"):
        q, q2 = "te gustaría", "te gustaría"
    elif comp.startswith("Tengo ganas de"):
        q, q2 = "tienes ganas de", "tienes ganas de"
    elif comp.startswith("Estoy pensando en"):
        q, q2 = "estás pensando en", "estás pensando en"
    else:
        q, q2 = "has decidido", "has decidido"
    return c([("user", comp.format(v=v)),
              ("assistant", aper(rng) + resp.format(q=q + " " + v))]), \
        meta("implicitos", "querer_infinitivo", "basica", 2,
             ["sujeto_implicito", "modal_querer"])


def g_sujeto_implicito_fui(rng):
    """«Fui a la oficina ayer.» -> «¿Fuiste? ¿Y qué tal?»"""
    lugar = rng.choice(SITIOS)
    mom = rng.choice(MOMENTOS)
    v = rng.choice(["ir", "volver", "llegar", "salir", "entrar", "viajar"])
    resp = rng.choice([
        "¿{f2}? ¿Y qué tal?",
        "¿{f2}? Cuéntame cómo fue.",
        "¿{f2}? ¿Solo?",
        "¿{f2}? No me habías dicho nada.",
    ])
    al = a_contraer(lugar)
    dc = de_contraer(lugar)
    if v == "ir":
        frase = "Fui {al} {m}."
        f2 = "fuiste {al}"
    elif v == "volver":
        frase = "Volví {dc} {m}."
        f2 = "volviste {dc}"
    elif v == "llegar":
        frase = "Llegué {al} {m}."
        f2 = "llegaste {al}"
    elif v == "salir":
        frase = "Salí {dc} {m}."
        f2 = "saliste {dc}"
    elif v == "entrar":
        frase = "Entré en {l} {m}."
        f2 = "entraste en {l}"
    else:
        frase = "Viajé {al} {m}."
        f2 = "viajaste {al}"
    return c([("user", frase.format(l=lugar, al=al, dc=dc, m=mom)),
              ("assistant", aper(rng) + resp.format(f2=f2.format(l=lugar, al=al, dc=dc)))]), \
        meta("implicitos", "indefinido_lugar", "basica", 2,
             ["sujeto_implicito", "pret_indefinido"])


def g_sujeto_implicito_pensaba(rng):
    """«Pensaba que era más fácil.» -> «¿Pensabas? Pues no lo es.»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Pensaba que {era} más fácil.".format(era="era")),
                  ("assistant", aper(rng) + "¿Pensabas? Pues la verdad es que no lo es.")]), \
            meta("implicitos", "imperfecto_pensaba", "basica", 2,
                 ["sujeto_implicito", "imperfecto"])
    return c([("user", "Pensaba que {era} buena idea, pero ya no lo tengo tan claro.".format(era="era")),
              ("assistant", aper(rng) + "¿Pensabas que era buena idea? ¿Y qué ha cambiado?")]), \
        meta("implicitos", "imperfecto_pensaba", "media", 2,
             ["sujeto_implicito", "imperfecto"])


CAERSE_OBJ = ["el móvil", "el teléfono", "las llaves", "la cartera", "el paraguas",
              "la tarjeta", "el bolígrafo", "el vaso", "el plato", "la taza",
              "el mando", "el libro", "las gafas", "el pendiente"]
ROMPERSE_OBJ = ["el móvil", "el coche", "el portátil", "la lavadora", "la nevera",
                "el microondas", "el mando", "la tele", "la bici", "el cristal"]
OLVIDARSE_OBJ = ["el paraguas", "las llaves", "la cartera", "el móvil", "los papeles",
                 "la cita", "la contraseña", "el carné", "la tarjeta"]


def _aux_pl(cosa):
    """'han' si el objeto es plural, si no 'ha'."""
    return "han" if cosa.startswith(("las ", "los ")) else "ha"


def g_se_me_cayo(rng):
    """«Se me ha caído el móvil.» -> «¿Se te ha caído? ¿Se ha roto?»"""
    opc = rng.randint(0, 2)
    if opc == 0:
        obj = rng.choice(CAERSE_OBJ)
        aux = _aux_pl(obj)
        return c([("user", "Se me {aux} caído {o}.".format(aux=aux, o=obj)),
                  ("assistant", aper(rng) + "¿Se te {aux} caído {o}? ¿Se ha roto?".format(aux=aux, o=obj))]), \
            meta("implicitos", "se_me", "basica", 2,
                 ["se_me_usuario", "se_te_usuario"])
    if opc == 1:
        obj = rng.choice(ROMPERSE_OBJ)
        return c([("user", "Se me ha roto {o} y no sé cómo arreglarlo.".format(o=obj)),
                  ("assistant", aper(rng) + "¿Se te ha roto {o}? Vaya, lo siento. ¿Quieres que te ayude?".format(o=obj))]), \
            meta("implicitos", "se_me", "basica", 2,
                 ["se_me_usuario", "se_te_usuario"])
    obj = rng.choice(OLVIDARSE_OBJ)
    aux = _aux_pl(obj)
    return c([("user", "Se me {aux} olvidado {o} otra vez.".format(aux=aux, o=obj)),
              ("assistant", aper(rng) + "¿Se te {aux} olvidado {o} otra vez? No pasa nada, siempre pasa.".format(aux=aux, o=obj))]), \
        meta("implicitos", "se_me", "basica", 2,
             ["se_me_usuario", "se_te_usuario"])


def g_me_he_olvidado(rng):
    """«Me he olvidado de las llaves.» -> «¿Te has olvidado?»"""
    cosa = rng.choice(OLVIDARSE_OBJ)
    dc = de_contraer(cosa)
    aux = _aux_pl(cosa)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me he olvidado {dc}.".format(dc=dc)),
                  ("assistant", aper(rng) + rng.choice([
                      "¿Te has olvidado {dc}? No pasa nada, seguro que aparece.",
                      "¿Te has olvidado {dc}? No me digas.",
                      "¿Te has olvidado {dc}? Pues vaya."]).format(dc=dc))]), \
            meta("implicitos", "reflexivo_olvidar", "basica", 2,
                 ["me_he_usuario", "te_has_usuario"])
    return c([("user", "Se me {aux} olvidado {c} en casa.".format(aux=aux, c=cosa)),
              ("assistant", aper(rng) + "¿Se te {aux} olvidado {c}? Pues no pasa nada, ya aparecerá.".format(aux=aux, c=cosa))]), \
        meta("implicitos", "reflexivo_olvidar", "basica", 2,
             ["se_me_usuario", "se_te_usuario"])


def g_me_apetece(rng):
    """«Me apetece un café.» -> «¿Te apetece? Pues vamos.»"""
    cosa = rng.choice(["un café", "un té", "una caña", "una cerveza", "un vino",
                       "una horchata", "un helado", "una tostada", "una pizza",
                       "un bocadillo", "chocolate", "una infusión", "un refresco"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me apetece {c}.".format(c=cosa)),
                  ("assistant", aper(rng) + "¿Te apetece {c}? Pues venga, vamos.".format(c=cosa))]), \
            meta("implicitos", "me_apetece", "basica", 2,
                 ["me_usuario", "te_usuario"])
    return c([("user", "Me apetece mucho {c} ahora mismo.".format(c=cosa)),
              ("assistant", aper(rng) + "Pues si te apetece {c}, deberías darte el capricho.".format(c=cosa))]), \
        meta("implicitos", "me_apetece", "basica", 2,
             ["me_usuario", "te_usuario"])


def g_me_he_comprado(rng):
    """«Me he comprado unas zapatillas.» -> «¿Te has comprado? ¿Cómo son?»"""
    cosa = rng.choice(["unas zapatillas", "unos pantalones", "una chaqueta",
                       "un abrigo", "un vestido", "un jersey", "un móvil nuevo",
                       "una tablet", "unos auriculares", "una bicicleta",
                       "una cazadora", "unos vaqueros", "un bolso", "una mochila"])
    opc = rng.randint(0, 2)
    if opc == 0:
        return c([("user", "Me he comprado {c}.".format(c=cosa)),
                  ("assistant", aper(rng) + "¿Te has comprado {c}? ¿Cómo son?".format(c=cosa))]), \
            meta("implicitos", "me_he_comprado", "basica", 2,
                 ["me_he_usuario", "te_has_usuario"])
    if opc == 1:
        return c([("user", "Por fin me he comprado {c}.".format(c=cosa)),
                  ("assistant", aper(rng) + "¿Por fin te has comprado {c}? ¡Enhorabuena!".format(c=cosa))]), \
            meta("implicitos", "me_he_comprado", "basica", 2,
                 ["me_he_usuario", "te_has_usuario"])
    return c([("user", "Me he comprado {c} en las rebajas.".format(c=cosa)),
              ("assistant", aper(rng) + "¿Te has comprado {c}? ¿Cuánto te ha costado?".format(c=cosa))]), \
        meta("implicitos", "me_he_comprado", "basica", 2,
             ["me_he_usuario", "te_has_usuario"])


def g_he_aprendido(rng):
    """«He aprendido a hacer paella.» -> «¿Has aprendido? ¡Qué bien!»"""
    cosa = rng.choice(["a hacer paella", "a tocar la guitarra", "a nadar",
                       "a programar", "a cocinar", "a bailar sevillanas",
                       "a montar en bici", "a esquiar", "a hacer pan",
                       "a jugar al ajedrez", "a hablar inglés", "a coser"])
    resp = rng.choice([
        "¿{h2}? ¡Qué bien!",
        "¿{h2}? Me alegro mucho.",
        "¿{h2}? Cuéntame cómo lo has conseguido.",
        "¿{h2}? Eso está muy bien.",
    ])
    return c([("user", "He aprendido {c}.".format(c=cosa)),
              ("assistant", aper(rng) + resp.format(h2=ha("tu", "aprender") + " " + cosa))]), \
        meta("implicitos", "he_aprendido", "basica", 2,
             ["sujeto_implicito", "primera_persona_usuario"])


def g_ire_manana(rng):
    """«Iré a la oficina mañana.» -> «¿Irás? ¿A qué hora?»"""
    lugar = rng.choice(SITIOS)
    al = a_contraer(lugar)
    v = rng.choice(["ir", "volver", "llegar", "salir", "venir", "viajar"])
    opc = rng.randint(0, 1)
    if opc == 0:
        f_yo = F(v, "yo", "fut")
        f_tu = F(v, "tu", "fut")
        return c([("user", "{f} {al} mañana.".format(f=f_yo, al=al)),
                  ("assistant", aper(rng) + "¿{f2}? ¿A qué hora?".format(f2=f_tu + " " + al))]), \
            meta("implicitos", "futuro", "basica", 2,
                 ["sujeto_implicito", "futuro"])
    f_yo = F(v, "yo", "fut")
    f_tu = F(v, "tu", "fut")
    return c([("user", "Mañana {f} {al}.".format(f=f_yo, al=al)),
              ("assistant", aper(rng) + "¿Mañana {f2}? Pues que tengas buen viaje.".format(f2=f_tu + " " + al))]), \
        meta("implicitos", "futuro", "basica", 2,
             ["sujeto_implicito", "futuro"])


def g_habia_pensado(rng):
    """«Había pensado llamarte.» -> «¿Habías pensado llamarme?»"""
    v = rng.choice(["llamarte", "escribirte", "avisarte", "invitarte", "contarte algo",
                    "preguntarte algo", "pedirte un favor", "proponerte algo"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Había pensado {v}.".format(v=v)),
                  ("assistant", aper(rng) + "¿Habías pensado {v}? Pues aquí me tienes.".format(v=v))]), \
            meta("implicitos", "pluscuamperfecto_habia", "media", 2,
                 ["sujeto_implicito", "pluscuamperfecto"])
    return c([("user", "Había pensado {v}, pero al final no me atreví.".format(v=v)),
              ("assistant", aper(rng) + "¿Habías pensado {v}? ¿Y por qué no te atreviste?".format(v=v))]), \
        meta("implicitos", "pluscuamperfecto_habia", "media", 2,
             ["sujeto_implicito", "pluscuamperfecto"])


def g_me_gustaria_cond(rng):
    """«Me gustaría aprender a cocinar.» -> «¿Te gustaría? Pues anímate.»"""
    act = rng.choice(ACTIVIDADES)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me gustaría {a}.".format(a=act)),
                  ("assistant", aper(rng) + "¿Te gustaría {a}? Pues anímate, que nunca es tarde.".format(a=act))]), \
            meta("implicitos", "condicional_gustaria", "basica", 2,
                 ["me_usuario", "te_usuario", "condicional"])
    return c([("user", "Me gustaría {a}, pero no tengo tiempo.".format(a=act)),
              ("assistant", aper(rng) + "¿Te gustaría {a}? Siempre se puede sacar un rato.".format(a=act))]), \
        meta("implicitos", "condicional_gustaria", "basica", 2,
             ["me_usuario", "te_usuario", "condicional"])


def g_estoy_pensando(rng):
    """«Estoy pensando en cambiar de trabajo.» -> «¿Estás pensando en cambiar de trabajo?»"""
    tema = rng.choice(["en cambiar de trabajo", "en mudarme de piso", "en comprarme un coche",
                       "en aprender inglés", "en dejar el gimnasio", "en apuntarme a un curso",
                       "en hacer un viaje", "en empezar a correr", "en cambiar el móvil",
                       "en montar un negocio", "en plantar un huerto", "en reformar la cocina"])
    return c([("user", "Estoy pensando {t}.".format(t=tema)),
              ("assistant", aper(rng) + "¿Estás pensando {t}? Cuéntame más.".format(t=tema))]), \
        meta("implicitos", "gerundio_estoy", "basica", 2,
             ["sujeto_implicito", "gerundio"])


def g_he_estado_ocupado(rng):
    """«He estado muy ocupado.» -> «¿Has estado muy ocupado? ¿Con qué?»"""
    gen = rng.choice(["m", "f"])
    adj = "ocupado" if gen == "m" else "ocupada"
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "He estado muy {a} toda la semana.".format(a=adj)),
                  ("assistant", aper(rng) + "¿Has estado muy {a}? ¿Con qué?".format(a=adj))]), \
            meta("implicitos", "he_estado", "basica", 2,
                 ["sujeto_implicito", "concordancia"])
    return c([("user", "Perdona, es que he estado {a}.".format(a=adj)),
              ("assistant", aper(rng) + "No pasa nada. ¿Has estado {a}? Cuéntame.".format(a=adj))]), \
        meta("implicitos", "he_estado", "basica", 2,
             ["sujeto_implicito", "concordancia"])


def g_puedo_ayudarte(rng):
    """«Puedo ayudarte con eso.» -> «¿Podrías? Gracias.»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Puedo ayudarte con eso si quieres.".format()),
                  ("assistant", aper(rng) + "¿Podrías? Te lo agradecería mucho.")]), \
            meta("implicitos", "poder_ayudar", "basica", 2,
                 ["sujeto_implicito", "poder"])
    return c([("user", "¿Puedes ayudarme con esto?".format()),
              ("assistant", aper(rng) + "Claro que puedo. Dime qué necesitas.")]), \
        meta("implicitos", "poder_ayudar", "basica", 2,
             ["sujeto_implicito", "poder", "me_usuario"])


def g_no_sabia(rng):
    """«No sabía que...» / «No sabías que...»"""
    tema = rng.choice([
        "cocinabas tan bien", "eras tan paciente", "eras de Madrid",
        "te gustaba el flamenco", "habías vivido en Barcelona", "tenías un perro",
        "tocabas la guitarra", "estabas aprendiendo alemán", "te gustaba tanto el fútbol",
        "habías corrido una maratón", "estabas leyendo ese libro", "eras tan puntual",
    ])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "No sabía que {t}.".format(t=tema)),
                  ("assistant", aper(rng) + "¿No sabías que {t}? Pues ahora ya lo sabes.".format(t=tema))]), \
            meta("implicitos", "no_sabia", "basica", 2,
                 ["sujeto_implicito", "imperfecto"])
    return c([("assistant", "No sabía que {t}.".format(t=tema)),
              ("user", "¿No sabías que {t}? Pues sí.".format(t=tema))]), \
        meta("implicitos", "no_sabia", "basica", 2,
             ["sujeto_implicito", "imperfecto", "yo_asistente"])


# ===========================================================================
# 3. ME / TE / MÍ / TI
# ===========================================================================
def g_que_me_ha_pasado(rng):
    """«¿Sabes qué me ha pasado?» -> «No, ¿qué te ha pasado?»"""
    opener = rng.choice([
        "¿Sabes qué me ha pasado?",
        "¿Sabes lo que me ha pasado?",
        "¿A que no sabes qué me ha pasado?",
        "¿A que no sabes lo que me ha pasado?",
        "¿Sabes qué me ha pasado hoy?",
        "¿Sabes qué me ha pasado esta mañana?",
        "¿Sabes qué me ha pasado esta tarde?",
        "¿Sabes qué me ha pasado ayer?",
    ])
    resp = rng.choice([
        "No, ¿qué te ha pasado?",
        "No, todavía no. ¿Qué te ha pasado?",
        "Pues no. ¿Qué te ha pasado?",
        "No me lo habías contado. ¿Qué te ha pasado?",
        "Aún no. ¿Qué te ha pasado?",
        "No. Cuéntame, ¿qué te ha pasado?",
    ])
    return c([("user", opener),
              ("assistant", aper(rng) + resp)]), \
        meta("me_te", "que_me_ha_pasado", "basica", 2,
             ["me_usuario", "te_usuario"])


def g_que_me_paso(rng):
    """«¿Sabes qué me pasó?» -> «No, ¿qué te pasó?»"""
    opener = rng.choice([
        "¿Sabes qué me pasó?",
        "¿Sabes qué me pasó ayer?",
        "¿Sabes qué me pasó el otro día?",
        "¿A que no sabes qué me pasó?",
    ])
    resp = rng.choice([
        "No, ¿qué te pasó?",
        "No, no me lo contaste. ¿Qué te pasó?",
        "Pues no. ¿Qué te pasó?",
    ])
    return c([("user", opener),
              ("assistant", aper(rng) + resp)]), \
        meta("me_te", "que_me_paso", "basica", 2,
             ["me_usuario", "te_usuario", "pret_indefinido"])


def g_que_me_esta_pasando(rng):
    """«¿Sabes qué me está pasando?» -> «No, ¿qué te está pasando?»"""
    opener = rng.choice([
        "¿Sabes qué me está pasando?",
        "¿Sabes qué me está pasando últimamente?",
        "¿Sabes qué me está pasando estos días?",
    ])
    resp = rng.choice([
        "No, ¿qué te está pasando?",
        "No me lo has contado. ¿Qué te está pasando?",
        "Pues no. ¿Qué te está pasando?",
    ])
    return c([("user", opener),
              ("assistant", aper(rng) + resp)]), \
        meta("me_te", "que_me_esta_pasando", "basica", 2,
             ["me_usuario", "te_usuario", "gerundio"])


def g_que_me_dijo(rng):
    """«¿Sabes qué me dijo X?» -> «No, ¿qué te dijo?»"""
    nombre = rng.choice(HOMBRES + MUJERES)
    opc = rng.randint(0, 2)
    if opc == 0:
        return c([("user", "¿Sabes qué me dijo {n}?".format(n=nombre)),
                  ("assistant", aper(rng) + "No, ¿qué te dijo?".format())]), \
            meta("me_te", "que_me_dijo", "basica", 2,
                 ["me_usuario", "te_usuario", "tercera_persona"])
    if opc == 1:
        return c([("user", "¿Sabes qué me ha contado {n}?".format(n=nombre)),
                  ("assistant", aper(rng) + "No, ¿qué te ha contado?".format())]), \
            meta("me_te", "que_me_dijo", "basica", 2,
                 ["me_usuario", "te_usuario", "tercera_persona"])
    return c([("user", "¿Sabes qué me han pedido {n} y los demás?".format(n=nombre)),
              ("assistant", aper(rng) + "No, ¿qué te han pedido?".format())]), \
        meta("me_te", "que_me_dijo", "basica", 2,
             ["me_usuario", "te_usuario", "tercera_persona"])


def g_que_me_has_hecho(rng):
    """«¿Sabes qué me has hecho?» -> «No, ¿qué te he hecho?»"""
    opener = rng.choice([
        "¿Sabes qué me has hecho?",
        "¿Sabes lo que me has hecho?",
        "¿A que no sabes qué me has hecho?",
    ])
    resp = rng.choice([
        "No, ¿qué te he hecho?",
        "No, no me acuerdo. ¿Qué te he hecho?",
        "Pues no. ¿Qué te he hecho?",
    ])
    return c([("user", opener),
              ("assistant", aper(rng) + resp)]), \
        meta("me_te", "que_me_has_hecho", "media", 2,
             ["me_usuario", "te_asistente", "has_usuario", "he_asistente"])


def g_te_acuerdas_me_dijiste(rng):
    """«¿Te acuerdas de lo que me dijiste?» -> «Sí, te lo dije.»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "¿Te acuerdas de lo que me dijiste?"),
                  ("assistant", aper(rng) + "Claro que me acuerdo. Te lo dije yo, ¿no?"),
                  ("user", "Sí, me lo dijiste tú.")]), \
            meta("me_te", "acuerdas_dijiste", "media", 3,
                 ["me_usuario", "te_asistente", "te_usuario", "me_asistente"])
    return c([("assistant", "¿Te acuerdas de lo que me dijiste?"),
              ("user", "Sí, te lo dije. ¿Por qué lo preguntas?"),
              ("assistant", "Por nada, solo quería comprobar que lo recordabas.")]), \
        meta("me_te", "acuerdas_dijiste", "media", 3,
             ["me_asistente", "te_usuario", "te_asistente", "me_usuario"])


def g_que_me_gusta(rng):
    """«¿Sabes qué me gusta?» -> «No, ¿qué te gusta?»"""
    sent = rng.choice([
        "me gusta", "me encanta", "me apetece", "me da miedo", "me da rabia",
        "me pone de los nervios", "me hace gracia", "me sorprende",
        "me preocupa", "me tranquiliza", "me aburre", "me cansa",
    ])
    q = rng.choice([
        "¿Sabes qué {s}?",
        "¿Sabes lo que {s}?",
        "¿A que no sabes qué {s}?",
        "¿Sabes qué {s} últimamente?",
    ])
    resp = rng.choice([
        "No, ¿qué {s2}?",
        "No, todavía no. ¿Qué {s2}?",
        "Pues no. ¿Qué {s2}?",
        "No me lo habías contado. ¿Qué {s2}?",
    ])
    swap = {"me": "te"}
    s2 = " ".join(swap.get(w, w) for w in sent.split())
    return c([("user", q.format(s=sent)),
              ("assistant", aper(rng) + resp.format(s2=s2))]), \
        meta("me_te", "que_me_gusta", "basica", 2,
             ["me_usuario", "te_usuario", "verbos_psicologicos"])


def g_que_me_han_dicho_de_ti(rng):
    """«¿Sabes qué me han dicho de ti?» -> «No, ¿qué te han dicho de mí?»"""
    opc = rng.randint(0, 2)
    if opc == 0:
        return c([("user", "¿Sabes qué me han dicho de ti?"),
                  ("assistant", aper(rng) + "No, ¿qué te han dicho de mí?")]), \
            meta("me_te", "dicho_de_ti", "media", 2,
                 ["me_usuario", "te_asistente", "ti_asistente", "mi_asistente"])
    if opc == 1:
        return c([("user", "¿Sabes qué me contaron sobre ti?"),
                  ("assistant", aper(rng) + "No, ¿qué te contaron sobre mí?")]), \
            meta("me_te", "dicho_de_ti", "media", 2,
                 ["me_usuario", "te_asistente", "ti_asistente", "mi_asistente"])
    return c([("user", "¿Sabes qué me han dicho de mí?"),
              ("assistant", aper(rng) + "No, ¿qué te han dicho de ti?")]), \
        meta("me_te", "dicho_de_ti", "media", 2,
             ["me_usuario", "te_usuario", "mi_usuario", "ti_usuario"])


def g_te_iba_a_decir(rng):
    """«¿Sabes lo que te iba a decir?» -> «No, ¿qué me ibas a decir?»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "¿Sabes lo que te iba a decir?"),
                  ("assistant", aper(rng) + "No, ¿qué me ibas a decir?")]), \
            meta("me_te", "te_iba_a_decir", "media", 2,
                 ["te_asistente", "me_asistente", "iba_usuario", "ibas_usuario"])
    return c([("assistant", "¿Sabes lo que te iba a decir?"),
              ("user", "No, ¿qué me ibas a decir?")]), \
        meta("me_te", "te_iba_a_decir", "media", 2,
             ["te_usuario", "me_usuario", "iba_asistente", "ibas_asistente"])


def g_te_cuento_algo(rng):
    """«¿Te cuento algo?» -> «Claro, cuéntame.»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "¿Te cuento algo?"),
                  ("assistant", aper(rng) + "Claro, cuéntame.")]), \
            meta("me_te", "te_cuento", "basica", 2,
                 ["te_asistente", "me_asistente"])
    return c([("assistant", "¿Te cuento algo?"),
              ("user", "Claro, cuéntame.")]), \
        meta("me_te", "te_cuento", "basica", 2,
             ["te_usuario", "me_usuario"])


def g_me_encanta_que(rng):
    """«Me encanta que me ayudes.» -> «Y a mí me encanta ayudarte.»"""
    v = rng.choice(["ayudes", "escuches", "aconsejes", "animes", "entiendas",
                    "acompañes", "recuerdes mis cosas", "me saques de dudas"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me encanta que me {v}.".format(v=v)),
                  ("assistant", aper(rng) + "Y a mí me encanta {inf}.".format(
                      inf={"ayudes": "ayudarte", "escuches": "escucharte", "aconsejes": "aconsejarte",
                           "animes": "animarte", "entiendas": "entenderte", "acompañes": "acompañarte",
                           "recuerdes mis cosas": "recordar tus cosas", "me saques de dudas": "sacarte de dudas"}[v]))]), \
            meta("me_te", "me_encanta_que", "media", 2,
                 ["me_usuario", "te_usuario", "subjuntivo"])
    return c([("assistant", "Me encanta que me {v}.".format(v=v)),
              ("user", "Y a mí me encanta {inf}.".format(
                  inf={"ayudes": "ayudarte", "escuches": "escucharte", "aconsejes": "aconsejarte",
                       "animes": "animarte", "entiendas": "entenderte", "acompañes": "acompañarte",
                       "recuerdes mis cosas": "recordar tus cosas", "me saques de dudas": "sacarte de dudas"}[v]))]), \
        meta("me_te", "me_encanta_que", "media", 2,
             ["me_asistente", "te_asistente", "subjuntivo"])


def g_me_pregunto_si(rng):
    """«Me pregunto si...» -> «¿Te preguntas si...?»"""
    tema = rng.choice([
        "voy a llegar a tiempo", "merece la pena", "podré terminar a tiempo",
        "es buena idea", "me habré equivocado", "habrá cambiado todo",
        "se acordará de mí", "tendremos suerte", "estará bien lo que he hecho",
        "habrá sitio", "le gustará", "tendré suficiente dinero",
    ])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me pregunto si {t}.".format(t=tema)),
                  ("assistant", aper(rng) + "¿Te preguntas si {t}? Pues seguro que sí.".format(t=tema))]), \
            meta("me_te", "me_pregunto", "basica", 2,
                 ["me_usuario", "te_usuario"])
    return c([("assistant", "Me pregunto si {t}.".format(t=tema)),
              ("user", "¿Te preguntas si {t}? Yo también.".format(t=tema))]), \
        meta("me_te", "me_pregunto", "basica", 2,
             ["me_asistente", "te_asistente"])


def g_me_da_igual(rng):
    """«Me da igual.» -> «¿Te da igual?»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me da igual lo que digan."),
                  ("assistant", aper(rng) + "¿Te da igual? Pues es buena actitud.")]), \
            meta("me_te", "me_da_igual", "basica", 2,
                 ["me_usuario", "te_usuario"])
    return c([("assistant", "Me da igual lo que elijas, lo importante es que estés contento."),
              ("user", "¿Te da igual? Pues entonces decido yo.")]), \
        meta("me_te", "me_da_igual", "basica", 2,
             ["me_asistente", "te_asistente"])


def g_no_me_digas(rng):
    """«¡No me digas!» / «¡No te lo puedo creer!»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "¡No me digas! ¿En serio?"),
                  ("assistant", aper(rng) + "¿Cómo no te lo voy a decir? Es la pura verdad.")]), \
            meta("me_te", "no_me_digas", "basica", 2,
                 ["me_usuario"])
    return c([("assistant", "¡No me digas! ¿Y eso cuándo pasó?"),
              ("user", "Te lo juro, pasó ayer.")]), \
        meta("me_te", "no_me_digas", "basica", 2,
             ["me_asistente"])


def g_me_parece_bien(rng):
    """«Me parece bien.» -> «¿Te parece bien?»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me parece bien lo que propones."),
                  ("assistant", aper(rng) + "¿Te parece bien? Me alegro. Entonces, adelante.")]), \
            meta("me_te", "me_parece", "basica", 2,
                 ["me_usuario", "te_usuario"])
    return c([("assistant", "Me parece bien que lo intentes."),
              ("user", "¿Te parece bien? Vale, pues lo intento.")]), \
        meta("me_te", "me_parece", "basica", 2,
             ["me_asistente", "te_asistente"])


def g_me_hace_falta(rng):
    """«Me hace falta...» -> «¿Te hace falta...?»"""
    cosa = rng.choice(["un descanso", "un café", "dinero", "tiempo", "un ordenador nuevo",
                       "unas vacaciones", "una pausa", "ayuda", "un abrazo",
                       "un buen paseo", "una siesta", "hablar con alguien"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me hace falta {c}.".format(c=cosa)),
                  ("assistant", aper(rng) + "¿Te hace falta {c}? Pues deberías darlo.".format(c=cosa))]), \
            meta("me_te", "me_hace_falta", "basica", 2,
                 ["me_usuario", "te_usuario"])
    return c([("assistant", "Me hace falta {c} para seguir ayudándote mejor.".format(c=cosa)),
              ("user", "¿Te hace falta {c}? Pues tómatelo.".format(c=cosa))]), \
        meta("me_te", "me_hace_falta", "basica", 2,
             ["me_asistente", "te_asistente"])


def g_te_toca_a_ti(rng):
    """«Te toca a ti.» -> «Me toca a mí.»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Te toca a ti decidir."),
                  ("assistant", aper(rng) + "¿Me toca a mí? Vale, decido yo.")]), \
            meta("me_te", "toca_a_ti", "basica", 2,
                 ["ti_asistente", "mi_asistente"])
    return c([("assistant", "Te toca a ti contarme cómo te ha ido."),
              ("user", "¿Me toca a mí? Bueno, pues escucha.")]), \
        meta("me_te", "toca_a_ti", "basica", 2,
             ["ti_usuario", "mi_usuario"])


def g_mi_opinion_tu_opinion(rng):
    """«En mi opinión...» / «En tu opinión...»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "En mi opinión, esta película es la mejor del año."),
                  ("assistant", aper(rng) + "¿En tu opinión es la mejor? Pues tendré que verla.")]), \
            meta("me_te", "mi_opinion", "basica", 2,
                 ["mi_usuario", "tu_usuario"])
    return c([("assistant", "En mi opinión, deberías descansar un poco."),
              ("user", "¿En tu opinión? Pues no sé si haré caso.")]), \
        meta("me_te", "mi_opinion", "basica", 2,
             ["mi_asistente", "tu_asistente"])


def g_no_me_importa(rng):
    """«No me importa.» -> «¿No te importa?»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "No me importa esperar."),
                  ("assistant", aper(rng) + "¿No te importa esperar? Perfecto, entonces sigo.")]), \
            meta("me_te", "no_me_importa", "basica", 2,
                 ["me_usuario", "te_usuario"])
    return c([("assistant", "No me importa repetírtelo las veces que haga falta."),
              ("user", "¿No te importa? Gracias.")]), \
        meta("me_te", "no_me_importa", "basica", 2,
             ["me_asistente", "te_asistente"])


def g_me_voy_te_vas(rng):
    """«Me voy.» -> «¿Te vas ya?»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me voy, que tengo prisa."),
                  ("assistant", aper(rng) + "¿Te vas ya? Pues hasta luego.")]), \
            meta("me_te", "me_voy", "basica", 2,
                 ["me_usuario", "te_usuario"])
    return c([("assistant", "Me voy a dejar de molestar."),
              ("user", "¿Te vas? No molestas, mujer.")]), \
        meta("me_te", "me_voy", "basica", 2,
             ["me_asistente", "te_asistente"])


def g_depende_de_mi(rng):
    """«Depende de mí.» / «Depende de ti.»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Eso depende de mí, no de ti."),
                  ("assistant", aper(rng) + "Tienes razón: depende de ti, y yo te ayudaré en lo que pueda.")]), \
            meta("me_te", "depende_de", "media", 2,
                 ["mi_usuario", "ti_asistente", "ti_usuario"])
    return c([("assistant", "Eso depende de ti, pero puedes contar conmigo."),
              ("user", "Depende de mí, sí. Y cuento contigo.")]), \
        meta("me_te", "depende_de", "media", 2,
             ["ti_usuario", "conmigo_usuario"])


def g_para_mi_para_ti(rng):
    """«Para mí...» / «Para ti...»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Para mí, este es el mejor momento del día."),
                  ("assistant", aper(rng) + "¿Para ti es el mejor momento? Pues me alegro de compartirlo contigo.")]), \
            meta("me_te", "para_mi", "basica", 2,
                 ["mi_usuario", "contigo_asistente"])
    return c([("assistant", "Para mí, lo más importante es que estés bien."),
              ("user", "¿Para ti? Vaya, gracias.")]), \
        meta("me_te", "para_mi", "basica", 2,
             ["mi_asistente"])


def g_me_has_fallado(rng):
    """«Me has fallado.» -> «No te he fallado.»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me has fallado, AI-ku."),
                  ("assistant", aper(rng) + "¿Te he fallado? Cuéntame qué ha pasado para poder arreglarlo.")]), \
            meta("me_te", "me_has_fallado", "media", 2,
                 ["me_usuario", "te_asistente", "has_usuario", "he_asistente"])
    return c([("assistant", "Me has fallado: no me dijiste que ibas a estar fuera."),
              ("user", "¿Te he fallado? Perdona, no volverá a pasar.")]), \
        meta("me_te", "me_has_fallado", "media", 2,
             ["me_asistente", "te_usuario", "has_usuario", "he_asistente"])


def g_si_yo_fuera_tu(rng):
    """«Si yo fuera tú...» -> «Si yo fuera tú...» (misma forma, perspectivas distintas)"""
    consejo = rng.choice([
        "descansaría un poco", "lo intentaría otra vez", "hablaría con ella",
        "no me preocuparía tanto", "lo dejaría para mañana", "pediría ayuda",
        "me lo tomaría con calma", "consultaría a un especialista",
        "haría una lista", "me lo pensaría dos veces", "iría a la farmacia",
        "llamaría a la oficina",
    ])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Si yo fuera tú, {c}.".format(c=consejo)),
                  ("assistant", aper(rng) + "Si yo fuera tú, {c}. Pero soy yo, así que te toca decidir a ti.".format(c=consejo))]), \
            meta("me_te", "si_yo_fuera_tu", "alta", 2,
                 ["yo_usuario", "tu_asistente", "condicional", "inversion"])
    return c([("assistant", "Si yo fuera tú, {c}.".format(c=consejo)),
              ("user", "Si yo fuera tú, {c}. Pero no soy tú, soy yo.".format(c=consejo))]), \
        meta("me_te", "si_yo_fuera_tu", "alta", 2,
             ["yo_asistente", "tu_usuario", "condicional", "inversion"])


def g_que_te_parece_si(rng):
    """«¿Qué te parece si...?» -> «Me parece bien.»"""
    plan = rng.choice([
        "vamos al cine", "pedimos una pizza", "hacemos una lista",
        "lo dejamos para mañana", "preguntamos a los demás", "buscamos otra opción",
        "miramos los horarios", "probamos el restaurante nuevo",
        "organizamos el viaje", "revisamos el presupuesto", "lo celebramos",
        "cambiamos de plan",
    ])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "¿Qué te parece si {p}?".format(p=plan)),
                  ("assistant", aper(rng) + "Me parece bien. {p2}.".format(p2=rng.choice([
                      "Vamos a ello", "Adelante", "Buena idea", "Hecho", "Vale"])))]), \
            meta("me_te", "que_te_parece", "basica", 2,
                 ["te_asistente", "me_asistente"])
    return c([("assistant", "¿Qué te parece si {p}?".format(p=plan)),
              ("user", "Me parece bien. {p2}.".format(p2=rng.choice([
                  "Vamos a ello", "Adelante", "Buena idea", "Hecho", "Vale"])))]), \
        meta("me_te", "que_te_parece", "basica", 2,
             ["te_usuario", "me_usuario"])


def g_lo_que_me_dijiste(rng):
    """«Lo que me dijiste...» con eco de segunda persona."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Lo que me dijiste ayer me ha dado mucho que pensar."),
                  ("assistant", aper(rng) + "¿Lo que te dije? Me alegro de que te hiciera pensar.")]), \
            meta("me_te", "lo_que_me_dijiste", "media", 2,
                 ["me_usuario", "te_asistente", "te_usuario"])
    return c([("assistant", "Lo que me dijiste ayer me ha dado mucho que pensar."),
              ("user", "¿Lo que te dije? Pues me alegro.")]), \
        meta("me_te", "lo_que_me_dijiste", "media", 2,
             ["me_asistente", "te_usuario", "te_asistente"])


def g_me_alegro_de_que(rng):
    """«Me alegro de que estés bien.» -> «Y yo de que estés bien tú.»"""
    subj_expr = rng.choice([
        ("estés bien", "estés bien"),
        ("te vaya bien", "te vaya bien"),
        ("hayas encontrado trabajo", "hayas encontrado trabajo"),
        ("lo hayas conseguido", "lo hayas conseguido"),
        ("te hayas divertido", "te hayas divertido"),
        ("estés contenta", "estés contento"),
    ])
    opc = rng.randint(0, 1)
    expr = subj_expr[0] if opc == 0 else subj_expr[1]
    if opc == 0:
        return c([("user", "Me alegro de que {e}.".format(e=expr)),
                  ("assistant", aper(rng) + "Y yo me alegro de que tú estés bien. Siempre.")]), \
            meta("me_te", "me_alegro_de_que", "media", 2,
                 ["me_usuario", "subjuntivo"])
    return c([("assistant", "Me alegro de que {e}.".format(e=expr)),
              ("user", "Y yo me alegro de que tú también estés bien.")]), \
        meta("me_te", "me_alegro_de_que", "media", 2,
             ["me_asistente", "subjuntivo"])


# ===========================================================================
# 4. NOSOTROS / NOS / NUESTRO
# ===========================================================================
def g_hemos_ganado(rng):
    """«¡Hemos ganado!» -> «¿En serio? ¿Qué habéis ganado?»"""
    cosa = rng.choice(["el partido", "el concurso", "la liga", "el torneo",
                       "la competición", "el premio", "la partida", "la final"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "¡Hemos ganado {c}!".format(c=cosa)),
                  ("assistant", aper(rng) + "¿En serio? ¿Qué habéis ganado? Cuéntame.".format(c=cosa))]), \
            meta("nosotros", "hemos_ganado", "basica", 2,
                 ["nosotros_usuario", "vosotros_asistente"])
    return c([("user", "¿Sabes que hemos ganado {c}?".format(c=cosa)),
              ("assistant", aper(rng) + "¡No me digas! ¿Cuándo habéis ganado?".format(c=cosa))]), \
        meta("nosotros", "hemos_ganado", "basica", 2,
             ["nosotros_usuario", "vosotros_asistente"])


def g_nos_hemos_mudado(rng):
    """«Nos hemos mudado.» -> «¿Cuándo os habéis mudado?»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Nos hemos mudado."),
                  ("assistant", aper(rng) + "¿Os habéis mudado? ¿Cuándo? ¿Y adónde?")]), \
            meta("nosotros", "nos_hemos_mudado", "basica", 2,
                 ["nos_usuario", "os_asistente"])
    return c([("user", "¿Sabes que nos hemos mudado al centro?"),
              ("assistant", aper(rng) + "¿Que os habéis mudado al centro? ¡Qué bien! ¿Os gusta el barrio?")]), \
        meta("nosotros", "nos_hemos_mudado", "basica", 2,
             ["nos_usuario", "os_asistente"])


def g_nos_vamos(rng):
    """«Nos vamos de vacaciones.» -> «¿Adónde os vais?»"""
    lugar = rng.choice(CIUDADES + PAISES)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Nos vamos de vacaciones a {l}.".format(l=lugar)),
                  ("assistant", aper(rng) + "¿Ah, sí? ¿Cuándo os vais?".format(l=lugar))]), \
            meta("nosotros", "nos_vamos", "basica", 2,
                 ["nos_usuario", "os_asistente"])
    return c([("user", "Este verano nos vamos a {l}.".format(l=lugar)),
              ("assistant", aper(rng) + "¿Os vais a {l}? ¡Qué envidia! ¿Cuánto tiempo?".format(l=lugar))]), \
        meta("nosotros", "nos_vamos", "basica", 2,
             ["nos_usuario", "os_asistente"])


def g_nos_ha_pasado(rng):
    """«¿Sabes qué nos ha pasado?» -> «No, ¿qué os ha pasado?»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "¿Sabes qué nos ha pasado?"),
                  ("assistant", aper(rng) + "No, ¿qué os ha pasado?")]), \
            meta("nosotros", "nos_ha_pasado", "basica", 2,
                 ["nos_usuario", "os_asistente"])
    return c([("user", "¿A que no sabes lo que nos ha pasado hoy?"),
              ("assistant", aper(rng) + "No tengo ni idea. ¿Qué os ha pasado?")]), \
        meta("nosotros", "nos_ha_pasado", "basica", 2,
             ["nos_usuario", "os_asistente"])


def g_nuestro_proyecto(rng):
    """«Nuestro proyecto...» -> «Vuestro proyecto...»"""
    cosa = rng.choice(["el proyecto", "el equipo", "el viaje", "el plan", "el negocio",
                       "el piso", "el coche", "el perro", "el huerto", "el grupo",
                       "la casa", "la empresa", "la boda", "la mudanza",
                       "la asociación", "la quedada", "la idea", "la página web"])
    if cosa.startswith("el "):
        n = "Nuestro " + sin_art(cosa)
        v = "Vuestro " + sin_art(cosa)
    else:
        n = "Nuestra " + sin_art(cosa)
        v = "Vuestra " + sin_art(cosa)
    estado = rng.choice(["está casi terminado", "va muy bien", "avanza despacio",
                         "está en marcha", "está pendiente de aprobar",
                         "va a ser la hostia", "está casi listo"])
    return c([("user", "{n} {e}.".format(n=n, e=estado)),
              ("assistant", aper(rng) + "{v} {e}? Me alegro mucho.".format(v=v, e=estado))]), \
        meta("nosotros", "nuestro", "basica", 2,
             ["nuestro_usuario", "vuestro_asistente", "posesivo"])


def g_hemos_terminado(rng):
    """«Hemos terminado el proyecto.» -> «¿Habéis terminado?»"""
    obj = el_obj(rng)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Hemos terminado {o}.".format(o=obj)),
                  ("assistant", aper(rng) + "¿Habéis terminado {o}? ¡Enhorabuena!".format(o=obj))]), \
            meta("nosotros", "hemos_terminado", "basica", 2,
                 ["nosotros_usuario", "vosotros_asistente"])
    return c([("user", "Por fin hemos terminado {o}.".format(o=obj)),
              ("assistant", aper(rng) + "¿Por fin habéis terminado? Eso hay que celebrarlo.")]), \
        meta("nosotros", "hemos_terminado", "basica", 2,
             ["nosotros_usuario", "vosotros_asistente"])


def g_que_habeis_hecho(rng):
    """AI-ku pregunta: «¿Qué habéis hecho?» -> «Hemos...»"""
    mom = rng.choice(MOMENTOS)
    v = rng.choice(["hacer", "ver", "comer", "visitar", "preparar", "organizar",
                    "cocinar", "planear", "decidir", "comprar"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("assistant", "¿Qué habéis hecho {m}?".format(m=mom)),
                  ("user", "Hemos {pp} un montón de cosas.".format(pp=formas(v)["pp"]))]), \
            meta("nosotros", "que_habeis_hecho", "basica", 2,
                 ["vosotros_asistente", "nosotros_usuario"])
    return c([("assistant", "¿Os lo habéis pasado bien {m}?".format(m=mom)),
              ("user", "Sí, nos lo hemos pasado genial.")]), \
        meta("nosotros", "que_habeis_hecho", "basica", 2,
             ["os_asistente", "nos_usuario"])


def g_nos_vemos(rng):
    """«Nos vemos mañana.» -> «Vale, nos vemos.» (nosotros inclusivo)"""
    mom = rng.choice(MOMENTOS_FUT)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Nos vemos {m}.".format(m=mom)),
                  ("assistant", aper(rng) + "Vale, nos vemos {m}.".format(m=mom))]), \
            meta("nosotros", "nos_vemos", "basica", 2,
                 ["nos_inclusivo"])
    return c([("assistant", "Nos vemos {m} para seguir con el proyecto.".format(m=mom)),
              ("user", "Vale, nos vemos {m}.".format(m=mom))]), \
        meta("nosotros", "nos_vemos", "basica", 2,
             ["nos_inclusivo"])


def g_nos_ayudamos(rng):
    """«Nos ayudamos mutuamente.»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Tú me ayudas a mí y yo te ayudo a ti: nos ayudamos mutuamente."),
                  ("assistant", aper(rng) + "Así es: nos ayudamos. Y me gusta cómo funciona.")]), \
            meta("nosotros", "nos_ayudamos", "media", 2,
                 ["me_usuario", "ti_asistente", "te_asistente", "mi_usuario", "nos_inclusivo"])
    return c([("assistant", "Yo te ayudo a ti y tú me ayudas a mí: nos ayudamos mutuamente."),
              ("user", "Exacto, nos ayudamos. Es un buen trato.")]), \
        meta("nosotros", "nos_ayudamos", "media", 2,
             ["te_usuario", "mi_usuario", "me_asistente", "ti_asistente", "nos_inclusivo"])


def g_nos_lo_pasamos(rng):
    """«Nos lo pasamos bomba.» -> «¿Os lo pasasteis bomba?»"""
    mom = rng.choice(MOMENTOS)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Nos lo pasamos bomba {m}.".format(m=mom)),
                  ("assistant", aper(rng) + "¿Os lo pasasteis bomba? Me alegro un montón.")]), \
            meta("nosotros", "nos_lo_pasamos", "basica", 2,
                 ["nos_usuario", "os_asistente"])
    return c([("user", "Nos lo hemos pasado muy bien {m}.".format(m=mom)),
              ("assistant", aper(rng) + "¿Os lo habéis pasado muy bien? Pues habrá que repetir.")]), \
        meta("nosotros", "nos_lo_pasamos", "basica", 2,
             ["nos_usuario", "os_asistente"])


def g_nos_hace_falta(rng):
    """«Nos hace falta...» -> «¿Os hace falta...?»"""
    cosa = rng.choice(["más tiempo", "un presupuesto", "otra persona", "una mesa más grande",
                       "un buen plan", "más presupuesto", "una pausa", "organización"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Nos hace falta {c}.".format(c=cosa)),
                  ("assistant", aper(rng) + "¿Os hace falta {c}? Pues habrá que buscarlo.".format(c=cosa))]), \
            meta("nosotros", "nos_hace_falta", "basica", 2,
                 ["nos_usuario", "os_asistente"])
    return c([("user", "Para terminar el trabajo nos hace falta {c}.".format(c=cosa)),
              ("assistant", aper(rng) + "Si os hace falta {c}, yo puedo ayudaros a conseguirlo.".format(c=cosa))]), \
        meta("nosotros", "nos_hace_falta", "basica", 2,
             ["nos_usuario", "os_asistente", "ayudaros"])


def g_os_he_preparado(rng):
    """«Os he preparado una sorpresa.» (AI-ku plural: AI-ku + equipo)"""
    sorpresa = rng.choice(["una sorpresa", "un resumen", "una lista de tareas",
                           "un plan", "una presentación", "un borrador"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("assistant", "Os he preparado {s}.".format(s=sorpresa)),
                  ("user", "¿Nos has preparado {s}? ¡Qué bien!".format(s=sorpresa))]), \
            meta("nosotros", "os_he_preparado", "media", 2,
                 ["os_asistente_plural", "nos_usuario"])
    return c([("assistant", "He preparado {s} para vosotros.".format(s=sorpresa)),
              ("user", "¿Para nosotros? Gracias, no hacía falta.")]), \
        meta("nosotros", "os_he_preparado", "media", 2,
             ["vosotros_usuario", "nosotros_usuario"])


def g_hemos_quedado(rng):
    """«Hemos quedado el sábado.» -> «¿Habéis quedado el sábado?»"""
    mom = rng.choice(["el sábado", "el domingo", "el viernes", "el jueves",
                      "mañana", "el fin de semana", "la semana que viene"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Hemos quedado {m}.".format(m=mom)),
                  ("assistant", aper(rng) + "¿Habéis quedado {m}? ¿Y adónde vais?".format(m=mom))]), \
            meta("nosotros", "hemos_quedado", "basica", 2,
                 ["nosotros_usuario", "vosotros_asistente"])
    return c([("user", "Al final hemos quedado {m} para tomar algo.".format(m=mom)),
              ("assistant", aper(rng) + "¿Habéis quedado {m}? Pues que os lo paséis bien.".format(m=mom))]), \
        meta("nosotros", "hemos_quedado", "basica", 2,
             ["nosotros_usuario", "vosotros_asistente"])


def g_nosotros_hemos_hecho(rng):
    """«Nosotros hemos hecho...» con pronombre explícito."""
    obj = el_obj(rng)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Nosotros hemos hecho {o}.".format(o=obj)),
                  ("assistant", aper(rng) + "¿Vosotros habéis hecho {o}? ¡Qué rápido!".format(o=obj))]), \
            meta("nosotros", "nosotros_explicito", "basica", 2,
                 ["nosotros_usuario", "vosotros_asistente"])
    return c([("user", "Nosotros ya hemos terminado {o}.".format(o=obj)),
              ("assistant", aper(rng) + "¿Vosotros ya habéis terminado? Pues enhorabuena.")]), \
        meta("nosotros", "nosotros_explicito", "basica", 2,
             ["nosotros_usuario", "vosotros_asistente"])


def g_nos_apetece(rng):
    """«Nos apetece...» -> «¿Os apetece...?»"""
    cosa = rng.choice(["un helado", "una pizza", "ir al cine", "dar un paseo",
                       "quedarnos en casa", "hacer una excursión", "ver una serie",
                       "ir a la playa", "tomar algo", "jugar a las cartas"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Nos apetece {c}.".format(c=cosa)),
                  ("assistant", aper(rng) + "¿Os apetece {c}? Pues no lo dudéis.".format(c=cosa))]), \
            meta("nosotros", "nos_apetece", "basica", 2,
                 ["nos_usuario", "os_asistente"])
    return c([("user", "Hoy nos apetece {c}.".format(c=cosa)),
              ("assistant", aper(rng) + "¿Hoy os apetece {c}? Pues hacedlo.".format(c=cosa))]), \
        meta("nosotros", "nos_apetece", "basica", 2,
             ["nos_usuario", "os_asistente"])


def g_nos_ha_costado(rng):
    """«Nos ha costado mucho.» -> «¿Os ha costado mucho?»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Nos ha costado mucho terminar."),
                  ("assistant", aper(rng) + "¿Os ha costado mucho? Pues el resultado habrá valido la pena.")]), \
            meta("nosotros", "nos_ha_costado", "basica", 2,
                 ["nos_usuario", "os_asistente"])
    return c([("user", "La verdad es que nos ha costado un montón."),
              ("assistant", aper(rng) + "¿Os ha costado un montón? Cuéntame qué ha pasado.")]), \
        meta("nosotros", "nos_ha_costado", "basica", 2,
             ["nos_usuario", "os_asistente"])


def g_os_recomiendo(rng):
    """«Os recomiendo...» / «Nos recomiendas...»"""
    cosa = rng.choice(["ese restaurante", "la película nueva", "ese libro",
                       "la serie de moda", "esa ruta de senderismo", "esa playa",
                       "el mercado del barrio", "ese concierto"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("assistant", "Os recomiendo {c}.".format(c=cosa)),
                  ("user", "¿Nos recomiendas {c}? Pues lo tendremos en cuenta.".format(c=cosa))]), \
            meta("nosotros", "os_recomiendo", "media", 2,
                 ["os_asistente_plural", "nos_usuario"])
    return c([("user", "¿Nos recomiendas algún sitio para comer?"),
              ("assistant", aper(rng) + "Os recomiendo {c}.".format(c=rng.choice(["el bar de la esquina", "la tasca de la plaza", "el asador de la calle Mayor", "la sidrería del centro"])))]), \
        meta("nosotros", "os_recomiendo", "media", 2,
             ["os_asistente_plural"])


def g_os_ayudo(rng):
    """«Os ayudo con eso.» -> «¿Nos ayudarías? Gracias.»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("assistant", "Os ayudo con eso si queréis."),
                  ("user", "¿Nos ayudarías? Te lo agradecemos mucho.")]), \
            meta("nosotros", "os_ayudo", "media", 2,
                 ["os_asistente_plural", "nos_usuario"])
    return c([("assistant", "Si queréis, os echo una mano con la mudanza."),
              ("user", "¿Nos echarías una mano? Eres un cielo.")]), \
        meta("nosotros", "os_ayudo", "media", 2,
             ["os_asistente_plural", "nos_usuario"])


# Registro de generadores por subcategoría
BASICA = [
    g_sabes_que_he_hecho, g_sabes_que_hice, g_sabes_que_voy_a_hacer,
    g_sabes_que_estoy_haciendo, g_sabes_que_estaba_haciendo,
    g_sabes_que_habia_hecho, g_sabes_que_he_dicho, g_sabes_que_quiero,
    g_sabes_que_me_gusta_hacer, g_sabes_que_pienso, g_te_he_contado_que,
    g_yo_soy_quien, g_quien_soy_yo, g_yo_no_tu_si, g_he_pensado_en_ti,
    g_me_alegro_verte,
]

IMPLICITOS = [
    g_sujeto_implicito_hecho, g_sujeto_implicito_estado, g_sujeto_implicito_quiero,
    g_sujeto_implicito_fui, g_sujeto_implicito_pensaba, g_se_me_cayo,
    g_me_he_olvidado, g_me_apetece, g_me_he_comprado, g_he_aprendido,
    g_ire_manana, g_habia_pensado, g_me_gustaria_cond, g_estoy_pensando,
    g_he_estado_ocupado, g_puedo_ayudarte, g_no_sabia,
]

ME_TE = [
    g_que_me_ha_pasado, g_que_me_paso, g_que_me_esta_pasando, g_que_me_dijo,
    g_que_me_has_hecho, g_te_acuerdas_me_dijiste, g_que_me_gusta,
    g_que_me_han_dicho_de_ti, g_te_iba_a_decir, g_te_cuento_algo,
    g_me_encanta_que, g_me_pregunto_si, g_me_da_igual, g_no_me_digas,
    g_me_parece_bien, g_me_hace_falta, g_te_toca_a_ti, g_mi_opinion_tu_opinion,
    g_no_me_importa, g_me_voy_te_vas, g_depende_de_mi, g_para_mi_para_ti,
    g_me_has_fallado, g_si_yo_fuera_tu, g_que_te_parece_si,
    g_lo_que_me_dijiste, g_me_alegro_de_que,
]

NOSOTROS = [
    g_hemos_ganado, g_nos_hemos_mudado, g_nos_vamos, g_nos_ha_pasado,
    g_nuestro_proyecto, g_hemos_terminado, g_que_habeis_hecho, g_nos_vemos,
    g_nos_ayudamos, g_nos_lo_pasamos, g_nos_hace_falta, g_os_he_preparado,
    g_hemos_quedado, g_nosotros_hemos_hecho, g_nos_apetece, g_nos_ha_costado,
    g_os_recomiendo, g_os_ayudo,
]
