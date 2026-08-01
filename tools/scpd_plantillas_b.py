# -*- coding: utf-8 -*-
"""
scpd_plantillas_b.py — Plantillas del SCPD (parte B).

Categorías: correferencia, memoria conversacional, conversaciones
multiturno, deixis, ambigüedad, contexto largo y casos adversariales.
"""

import random
from scpd_verbos import formas
from scpd_pools import *
from scpd_plantillas_a import (F, ha, habia, habre, ger, va, subj, subjimp,
                               c, meta, aper, vc, el_obj, sin_art, un_obj,
                               mi_obj, tu_obj, a_contraer, de_contraer,
                               lo_de_contraer, cap, PP_VERBOS, IND_VERBOS,
                               OBJ_COMPLETAR, PARES_HECHO)


# ===========================================================================
# 5. CORREFERENCIA
# ===========================================================================
def _historia_personas(rng):
    """Elige 1-2 personas para las historias de correferencia."""
    if rng.random() < 0.5:
        a = rng.choice(MUJERES)
        b = rng.choice(MUJERES)
        while b == a:
            b = rng.choice(MUJERES)
        return a, b, "f", "f"
    a = rng.choice(HOMBRES)
    b = rng.choice(HOMBRES)
    while b == a:
        b = rng.choice(HOMBRES)
    return a, b, "m", "m"


def g_coref_quien_es(rng):
    """Mini-historia + «¿A quién se refiere X?» con respuesta resuelta."""
    a, b, g1, g2 = _historia_personas(rng)
    opc = rng.randint(0, 4)
    if opc == 0:
        # La que habló primero es la referente
        adj = "contenta" if g1 == "f" else "contento"
        hist = "{a} entró en la oficina y saludó a {b}. {pr} estaba muy {adj}.".format(
            a=a, b=b, pr="Ella" if g1 == "f" else "Él", adj=adj)
        preg = "¿A quién se refiere «{pr}»?".format(pr="ella" if g1 == "f" else "él")
        resp = "{a}, porque {pr} es quien entró y saludó.".format(
            a=a, pr="ella" if g1 == "f" else "él")
    elif opc == 1:
        hist = "{a} llamó a {b} y {pr} le pidió que trajera los documentos.".format(
            a=a, b=b, pr="ella" if g1 == "f" else "él")
        preg = "¿Quién pidió los documentos, {a} o {b}?".format(a=a, b=b)
        resp = "{a}: {pr2} fue quien los pidió.".format(
            a=a, pr2="ella" if g1 == "f" else "él")
    elif opc == 2:
        hist = "{a} y {b} quedaron ayer. {a} llevó el regalo y se lo dio a {b}.".format(a=a, b=b)
        preg = "¿Quién recibió el regalo, {a} o {b}?".format(a=a, b=b)
        resp = "{b}: {a} se lo dio.".format(a=a, b=b)
    elif opc == 3:
        sal = "la saludó" if g2 == "f" else "lo saludó"
        hist = "Cuando {a} vio a {b}, {pr} sonrió y {sal} con la mano.".format(
            a=a, b=b, pr="ella" if g1 == "f" else "él", sal=sal)
        preg = "¿Quién sonrió?".format()
        resp = "{a}, que fue quien vio a {b}.".format(a=a, b=b)
    else:
        hist = "{b} le contó a {a}: «he aprobado el examen».".format(a=a, b=b)
        preg = "¿Quién aprobó el examen?".format()
        resp = "{b}: fue quien dijo «he aprobado».".format(b=b)
    return c([("user", hist + " " + preg),
              ("assistant", aper(rng) + resp)]), \
        meta("correferencia", "quien_es", "media", 2,
             ["tercera_persona", "resolucion", "ello"])


def g_coref_ella_se_lo(rng):
    """Resolución con doble objeto: «Ella se lo dio»."""
    a, b, g1, g2 = _historia_personas(rng)
    verbo = rng.choice(["dio", "entregó", "devolvió", "prestó", "regaló", "enseñó"])
    obj = sin_art(el_obj(rng))
    hist = "{a} llevaba {o} en la mano y se {v} a {b}.".format(
        a=a, o=obj, v=verbo, b=b)
    preg = "¿Quién {v} {o}?".format(v=verbo, o=obj)
    resp = "{a}: fue quien {v} {o} a {b}.".format(a=a, v=verbo, o=obj, b=b)
    return c([("user", hist + " " + preg),
              ("assistant", aper(rng) + resp)]), \
        meta("correferencia", "se_lo", "media", 2,
             ["tercera_persona", "objeto_indirecto", "resolucion"])


def g_coref_su(rng):
    """«Su» posesivo con referente claro o genuinamente ambiguo."""
    a, b, g1, g2 = _historia_personas(rng)
    opc = rng.randint(0, 3)
    if opc == 0:
        hist = "{a} y {b} cenaron en casa de {a}. Su casa está cerca del centro.".format(a=a, b=b)
        preg = "¿De quién es la casa?"
        resp = "De {a}: la frase dice que cenaron en casa de {a}, así que «su casa» es la suya.".format(a=a)
    elif opc == 1:
        hist = "{a} recogió a {b} en el coche de {b}.".format(a=a, b=b)
        preg = "¿De quién era el coche?"
        resp = "De {b}: la frase lo dice claramente, «el coche de {b}».".format(b=b)
    elif opc == 2:
        hist = "{a} recogió a {b} en su coche.".format(a=a, b=b)
        preg = "¿De quién era el coche?"
        resp = "Es ambiguo: «su coche» podría ser el de {a} o el de {b}. Con esa frase no se puede saber.".format(a=a, b=b)
        return c([("user", hist + " " + preg),
                  ("assistant", aper(rng) + resp)]), \
            meta("correferencia", "su_ambiguo", "media", 2,
                 ["posesivo", "ambiguedad"])
    else:
        hist = "{a} guardó la cartera de {b} en su bolso.".format(a=a, b=b)
        preg = "¿De quién es el bolso?"
        resp = "De {a}: fue quien guardó la cartera, y el bolso es suyo.".format(a=a)
    return c([("user", hist + " " + preg),
              ("assistant", aper(rng) + resp)]), \
        meta("correferencia", "su", "media", 2,
             ["posesivo", "resolucion"])


def g_coref_la_llame(rng):
    """«La llamé» / «Lo llamé» con persona femenina/masculina."""
    mujer = rng.choice(MUJERES)
    hombre = rng.choice(HOMBRES)
    opc = rng.randint(0, 2)
    if opc == 0:
        return c([("user", "Ayer hablé por teléfono con {m}. La llamé por la tarde.".format(m=mujer)),
                  ("assistant", aper(rng) + "¿Llamaste a {m} por la tarde? ¿Y qué te contó?".format(m=mujer))]), \
            meta("correferencia", "la_femenino", "basica", 2,
                 ["la_objeto", "femenino"])
    if opc == 1:
        return c([("user", "Ayer hablé por teléfono con {h}. Lo llamé por la tarde.".format(h=hombre)),
                  ("assistant", aper(rng) + "¿Llamaste a {h}? ¿Y qué te contó?".format(h=hombre))]), \
            meta("correferencia", "lo_masculino", "basica", 2,
                 ["lo_objeto", "masculino"])
    return c([("user", "He visto a {m} y la he saludado.".format(m=mujer)),
              ("assistant", aper(rng) + "Bien hecho: siempre hay que saludar a {m}.".format(m=mujer))]), \
        meta("correferencia", "la_femenino", "basica", 2,
             ["la_objeto", "femenino"])


def g_coref_le_dije(rng):
    """«Le dije» — dativo con referente explícito."""
    persona = rng.choice(HOMBRES + MUJERES)
    obj = el_obj(rng)
    lst = "lista" if obj.startswith("la ") else "listo"
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "A {p} le dije que {o} estaba {lst}.".format(p=persona, o=obj, lst=lst)),
                  ("assistant", aper(rng) + "¿Se lo dijiste a {p}? Pues bien.".format(p=persona))]), \
            meta("correferencia", "le_dativo", "basica", 2,
                 ["le_dativo", "se_lo"])
    return c([("user", "{p} me pidió que le guardara {o}.".format(p=persona, o=obj)),
              ("assistant", aper(rng) + "¿{p} te pidió que le guardaras {o}? ¿Y lo hiciste?".format(p=persona, o=obj))]), \
        meta("correferencia", "le_dativo", "basica", 2,
             ["le_dativo", "me_usuario", "te_usuario"])


def g_coref_le_dije_obj(rng):
    """«Le dije» con objeto con artículo (variante)."""
    persona = rng.choice(HOMBRES + MUJERES)
    obj = el_obj(rng)
    lst = "lista" if obj.startswith("la ") else "listo"
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Le dije a {p} que {o} estaba {lst}.".format(p=persona, o=obj, lst=lst)),
                  ("assistant", aper(rng) + "¿Se lo dijiste a {p}? Pues bien.".format(p=persona))]), \
            meta("correferencia", "le_dativo", "basica", 2,
                 ["le_dativo", "se_lo"])
    return c([("user", "{p} me pidió que le guardara {o}.".format(p=persona, o=obj)),
              ("assistant", aper(rng) + "¿{p} te pidió que le guardaras {o}? ¿Y lo hiciste?".format(p=persona, o=obj))]), \
        meta("correferencia", "le_dativo", "basica", 2,
             ["le_dativo", "me_usuario", "te_usuario"])


def g_coref_ellos_ellas(rng):
    """Plurales: ellos/ellas/los/las."""
    opc = rng.randint(0, 2)
    if opc == 0:
        nombres = rng.sample(HOMBRES, 2)
        return c([("user", "{a} y {b} vinieron ayer. Ellos me ayudaron con la mudanza.".format(a=nombres[0], b=nombres[1])),
                  ("assistant", aper(rng) + "¿Ellos te ayudaron? Pues vaya equipazo.".format())]), \
            meta("correferencia", "ellos", "basica", 2,
                 ["ellos", "plural"])
    if opc == 1:
        nombres = rng.sample(MUJERES, 2)
        return c([("user", "{a} y {b} vinieron ayer. Ellas me ayudaron con la mudanza.".format(a=nombres[0], b=nombres[1])),
                  ("assistant", aper(rng) + "¿Ellas te ayudaron? Pues vaya equipazo.".format())]), \
            meta("correferencia", "ellas", "basica", 2,
                 ["ellas", "plural"])
    nombres = rng.sample(MUJERES + HOMBRES, 2)
    return c([("user", "He invitado a {a} y a {b} a cenar. Los espero a las nueve.".format(a=nombres[0], b=nombres[1])),
              ("assistant", aper(rng) + "¿Los esperas a las nueve? Pues que no falten.".format())]), \
        meta("correferencia", "los_plural", "basica", 2,
             ["los_objeto", "plural"])


def g_coref_mismo_rol(rng):
    """Dos entidades con el mismo rol: el profesor y el alumno."""
    rol1 = rng.choice(["el profesor", "el alumno", "el médico", "el jefe", "el vecino",
                       "el entrenador", "el recepcionista", "el camarero"])
    rol2 = rng.choice(["el alumno", "el profesor", "el paciente", "el empleado",
                       "el otro vecino", "el jugador", "el cliente", "el cocinero"])
    while rol2 == rol1:
        rol2 = rng.choice(["el alumno", "el profesor", "el paciente", "el empleado",
                           "el otro vecino", "el jugador", "el cliente", "el cocinero"])
    accion = rng.choice([
        "le preguntó la hora", "le dio la mano", "le sonrió", "le pidió disculpas",
        "le devolvió el bolígrafo", "le guiñó un ojo", "le dijo que llegaría tarde",
        "le pasó el documento",
    ])
    r2c = "al " + rol2[3:] if rol2.startswith("el ") else "a " + rol2
    return c([("user", "{r1} entró y {a} {r2c}.".format(r1=rol1, a=accion, r2c=r2c)),
              ("assistant", aper(rng) + "Entonces {r1} fue quien {a2} {r2c}.".format(
                  r1=rol1, a2=accion, r2c=r2c))]), \
        meta("correferencia", "mismo_rol", "media", 2,
             ["roles_similares", "resolucion"])


def g_coref_ai_ku_ella(rng):
    """AI-ku como referente de «ella»: el usuario habla de ella en 3ª persona."""
    opc = rng.randint(0, 3)
    if opc == 0:
        return c([("user", "AI-ku me ayudó ayer. Ella me explicó el problema."),
                  ("assistant", aper(rng) + "Me alegro de haberte podido ayudar.")]), \
            meta("correferencia", "ai_ku_ella", "basica", 2,
                 ["ella_ai_ku", "yo_asistente"])
    if opc == 1:
        return c([("user", "He estado hablando con AI-ku. Su respuesta me ayudó mucho."),
                  ("assistant", aper(rng) + "Me alegro mucho de que mi respuesta te haya servido.")]), \
            meta("correferencia", "ai_ku_su", "basica", 2,
                 ["su_ai_ku", "mi_asistente"])
    if opc == 2:
        return c([("user", "Hablé con ella ayer y me dejó clarísimo el tema.".format()),
                  ("assistant", aper(rng) + "¿Conmigo? Sí, ayer estuvimos hablando de eso.")]), \
            meta("correferencia", "ella_ai_ku", "media", 2,
                 ["ella_ai_ku", "conmigo_asistente"])
    return c([("user", "Le pregunté a AI-ku y ella me dijo que era buena idea."),
              ("assistant", aper(rng) + "Y sigo pensando que es buena idea, sí.")]), \
        meta("correferencia", "ai_ku_ella", "basica", 2,
             ["ella_ai_ku", "yo_asistente"])


def g_coref_yo_en_cita(rng):
    """Cita: «me dijo: "yo..."» — el yo de la cita no es el usuario."""
    amigo = rng.choice(AMIGOS_M + AMIGOS_F)
    frase = rng.choice([
        "yo creo que deberías descansar", "yo no pienso ir", "yo ya lo sabía",
        "yo me apunto", "yo no tengo tiempo", "yo te aviso", "yo lo haré mañana",
        "yo prefiero quedarme en casa",
    ])
    return c([("user", "{a} me dijo: «{f}».".format(a=amigo, f=frase)),
              ("assistant", aper(rng) + "Entonces esa persona te dijo eso a ti. ¿Y tú qué le respondiste?")]), \
        meta("correferencia", "yo_en_cita", "alta", 2,
             ["cita", "yo_tercero", "desambiguacion"])


def g_coref_distancias(rng):
    """Entidad introducida varias frases antes dentro del mismo turno."""
    persona = rng.choice(HOMBRES + MUJERES)
    pr = "ella" if persona in MUJERES else "él"
    vobj = "verla" if persona in MUJERES else "verle"
    lugar = rng.choice(CIUDADES)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "El mes pasado estuve en {l} por trabajo. Allí coincidí con {p}. Me alegré mucho de {vobj}: {pr2} estaba de paso.".format(
            l=lugar, p=persona, vobj=vobj, pr2=pr)),
                  ("assistant", aper(rng) + "Qué casualidad: {pr2} estaba en {l} el mismo día que tú.".format(
                      pr2=pr, l=lugar))]), \
            meta("correferencia", "distancia", "alta", 2,
                 ["antecedente_lejano", "tercera_persona"])
    return c([("user", "¿Te acuerdas de {p}? El que conocimos en {l}. {pr2} nos contó que vivía allí.".format(
        p=persona, l=lugar, pr2="Ella" if persona in MUJERES else "Él")),
              ("assistant", aper(rng) + "Claro que me acuerdo de {p}. ¿Cómo está {pr2}?".format(
                  p=persona, pr2=pr))]), \
        meta("correferencia", "distancia", "media", 2,
             ["antecedente_lejano", "tercera_persona"])


# ===========================================================================
# 6. MEMORIA CONVERSACIONAL
# ===========================================================================
# Pares de hechos: (frase del usuario, pregunta posterior, respuesta)
HECHOS_MEMORIA = None


def _hecho(rng):
    """Genera un (frase, pregunta, respuesta) de memoria."""
    opc = rng.randint(0, 11)
    if opc == 0:
        n = rng.choice(HOMBRES)
        f = "Mi hermano se llama {n}.".format(n=n)
        q = "¿Cómo se llama mi hermano?"
        r = "{n}.".format(n=n)
    elif opc == 1:
        n = rng.choice(MUJERES)
        f = "Mi hermana se llama {n}.".format(n=n)
        q = "¿Cómo se llama mi hermana?"
        r = "{n}.".format(n=n)
    elif opc == 2:
        n = rng.choice(["Luna", "Toby", "Nala", "Rocky", "Coco", "Kira", "Bruno",
                        "Lola", "Trufa", "Chispa", "Pipa", "Milo"])
        f = "Mi perro se llama {n}.".format(n=n)
        q = "¿Cómo se llama mi perro?"
        r = "{n}.".format(n=n)
    elif opc == 3:
        n = rng.choice(["Misi", "Molly", "Garfield", "Luna", "Sombra", "Whisky",
                        "Canela", "Tigre", "Mia", "Nube"])
        f = "Mi gato se llama {n}.".format(n=n)
        q = "¿Cómo se llama mi gato?"
        r = "{n}.".format(n=n)
    elif opc == 4:
        dia = rng.choice([str(d) for d in range(1, 29)])
        mes = rng.choice(MESES)
        f = "Mi cumpleaños es el {d} de {m}.".format(d=dia, m=mes)
        q = "¿Cuándo es mi cumpleaños?"
        r = "El {d} de {m}.".format(d=dia, m=mes)
    elif opc == 5:
        cid = rng.choice(CIUDADES)
        f = "Voy a viajar a {c} el mes que viene.".format(c=cid)
        q = "¿Adónde voy a viajar el mes que viene?"
        r = "A {c}.".format(c=cid)
    elif opc == 6:
        comida = rng.choice(COMIDAS_M + COMIDAS_F)
        f = "Mi comida favorita es {c}.".format(c=comida)
        q = "¿Cuál es mi comida favorita?"
        r = "{c}.".format(c=comida.capitalize())
    elif opc == 7:
        obj = el_obj(rng)
        f = "Estoy trabajando en {o}.".format(o=obj)
        q = "¿En qué estoy trabajando?"
        r = "En {o}.".format(o=obj)
    elif opc == 8:
        dia = rng.choice(DIAS)
        f = "Tengo una entrevista el {d}.".format(d=dia)
        q = "¿Cuándo tengo la entrevista?"
        r = "El {d}.".format(d=dia)
    elif opc == 9:
        p = rng.choice(FAMILIARES_F + FAMILIARES_M)
        n = rng.choice(HOMBRES if p in FAMILIARES_M else MUJERES)
        f = "{p} se llama {n}.".format(p=p, n=n)
        q = "¿Cómo se llama {p}?".format(p=p)
        r = "{n}.".format(n=n)
    elif opc == 10:
        lugar = rng.choice(SITIOS)
        al = a_contraer(lugar)
        f = "Voy {al} todas las semanas.".format(al=al)
        q = "¿Adónde voy todas las semanas?"
        r = al.capitalize() + "."
    else:
        libro = rng.choice(["«Cien años de soledad»", "«La sombra del viento»",
                            "«El Quijote»", "«La casa de los espíritus»",
                            "«Los santos inocentes»", "«La colmena»", "«Nada»"])
        f = "Estoy leyendo {l}.".format(l=libro)
        q = "¿Qué estoy leyendo?"
        r = "{l}.".format(l=libro)
    return f, q, r


def g_memoria_directa(rng):
    """4 turnos: hecho -> eco -> pregunta -> respuesta."""
    f, q, r = _hecho(rng)
    reacc = rng.choice([
        "Entendido. Lo tendré en cuenta.",
        "Vale, lo apunto.",
        "De acuerdo, me acordaré.",
        "Perfecto, no se me olvidará.",
        "Me parece bien.",
        "Lo recordaré.",
    ])
    return c([("user", f),
              ("assistant", aper(rng) + reacc),
              ("user", q),
              ("assistant", aper(rng) + r)]), \
        meta("memoria", "directa", "media", 4,
             ["memoria", "antecedente_lejano", "posesivos"])


def g_memoria_confirmacion(rng):
    """4 turnos: hecho -> eco -> pregunta de confirmación -> respuesta."""
    f, q, r = _hecho(rng)
    reacc = rng.choice([
        "Entendido. Lo tendré en cuenta.",
        "Vale, lo apunto.",
        "De acuerdo, me acordaré.",
        "Perfecto, no se me olvidará.",
    ])
    q2 = rng.choice([
        "¿Te acuerdas de lo que te he dicho?",
        "¿Lo has apuntado?",
        "¿Me oyes?",
        "¿Te has enterado de lo que te he contado?",
    ])
    r2 = rng.choice([
        "Sí, me acuerdo perfectamente: {r}",
        "Claro que sí: {r}",
        "Por supuesto: {r}",
        "Sí, lo tengo anotado: {r}",
    ])
    return c([("user", f),
              ("assistant", aper(rng) + reacc),
              ("user", q2),
              ("assistant", aper(rng) + r2.format(r=r))]), \
        meta("memoria", "confirmacion", "media", 4,
             ["memoria", "te_has_enterado", "me_acuerdo"])


def g_memoria_nombre(rng):
    """El nombre del usuario y el de AI-ku: no confundirlos."""
    n = rng.choice(HOMBRES + MUJERES)
    opc = rng.randint(0, 3)
    if opc == 0:
        return c([("user", "Me llamo {n}.".format(n=n)),
                  ("assistant", aper(rng) + "Encantada, {n}. Yo soy AI-ku.".format(n=n)),
                  ("user", "¿Cómo me llamo?"),
                  ("assistant", aper(rng) + "Te llamas {n}.".format(n=n))]), \
            meta("memoria", "nombre_usuario", "media", 4,
                 ["nombre", "te_llamas", "yo_asistente"])
    if opc == 1:
        return c([("user", "Me llamo {n}.".format(n=n)),
                  ("assistant", aper(rng) + "Encantada, {n}. Yo soy AI-ku.".format(n=n)),
                  ("user", "¿Y tú cómo te llamas?"),
                  ("assistant", aper(rng) + "Yo soy AI-ku, tu asistente.")]), \
            meta("memoria", "nombre_ai_ku", "media", 4,
                 ["nombre", "yo_soy_ai_ku"])
    if opc == 2:
        return c([("user", "¿Cómo te llamas?"),
                  ("assistant", aper(rng) + "Me llamo AI-ku."),
                  ("user", "¿Y yo? ¿Sabes cómo me llamo?"),
                  ("assistant", aper(rng) + "No me lo has dicho todavía. ¿Cómo te llamas?")]), \
            meta("memoria", "nombre_ai_ku", "media", 4,
                 ["me_llamo_asistente", "te_llamas_usuario"])
    return c([("user", "Soy {n}, por si no te acuerdas.".format(n=n)),
              ("assistant", aper(rng) + "Claro que me acuerdo: te llamas {n}.".format(n=n))]), \
        meta("memoria", "nombre_usuario", "basica", 2,
             ["te_llamas", "memoria"])


def g_memoria_doble_hecho(rng):
    """6 turnos con dos hechos y dos preguntas."""
    f1, q1, r1 = _hecho(rng)
    f2, q2, r2 = _hecho(rng)
    reacc = rng.choice([
        "Entendido. Lo tendré en cuenta.",
        "Vale, lo apunto.",
        "De acuerdo, me acordaré.",
    ])
    reacc2 = rng.choice([
        "Entendido, también lo apunto.",
        "Vale, apuntado.",
        "De acuerdo, me acordaré de las dos cosas.",
    ])
    return c([("user", f1),
              ("assistant", aper(rng) + reacc),
              ("user", f2),
              ("assistant", aper(rng) + reacc2),
              ("user", q1),
              ("assistant", aper(rng) + r1),
              ("user", q2),
              ("assistant", aper(rng) + r2)]), \
        meta("memoria", "doble_hecho", "alta", 8,
             ["memoria", "antecedente_lejano", "dos_entidades"])


def g_memoria_ai_ku_dice(rng):
    """AI-ku recuerda lo que el usuario dijo y lo reformula en 2ª persona."""
    obj = sin_art(el_obj(rng))
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me encanta {o}.".format(o=obj)),
                  ("assistant", aper(rng) + "Sí, ya me lo dijiste: te encanta {o}.".format(o=obj))]), \
            meta("memoria", "reformulacion", "media", 2,
                 ["te_encanta", "reformulacion", "me_dijiste"])
    return c([("user", "Odio {o}.".format(o=obj)),
              ("assistant", aper(rng) + "Ya me lo habías contado: odias {o}.".format(o=obj))]), \
        meta("memoria", "reformulacion", "media", 2,
             ["odias", "reformulacion"])


def g_memoria_plan(rng):
    """Plan acordado en el turno 1 y recordado después."""
    plan = rng.choice([
        "quedamos mañana a las diez", "nos vemos el sábado",
        "te aviso cuando termine", "te envío el documento mañana",
        "lo revisamos el jueves", "te llamo esta tarde",
        "te paso el presupuesto el lunes", "lo dejamos para el fin de semana",
    ])
    eco = {
        "quedamos mañana a las diez": "quedamos mañana a las diez",
        "nos vemos el sábado": "nos vemos el sábado",
        "te aviso cuando termine": "me avisas cuando termines",
        "te envío el documento mañana": "me envías el documento mañana",
        "lo revisamos el jueves": "lo revisamos el jueves",
        "te llamo esta tarde": "me llamas esta tarde",
        "te paso el presupuesto el lunes": "me pasas el presupuesto el lunes",
        "lo dejamos para el fin de semana": "lo dejamos para el fin de semana",
    }[plan]
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Vale, {p}.".format(p=plan)),
                  ("assistant", aper(rng) + "Hecho. {p2}.".format(p2=rng.choice([
                      "Lo apunto", "Me parece bien", "Queda dicho", "Perfecto"]))),
                  ("user", "¿Qué habíamos quedado?"),
                  ("assistant", aper(rng) + "Quedamos en que {eco}.".format(eco=eco))]), \
            meta("memoria", "plan", "media", 4,
                 ["memoria", "habiamos_quedado"])
    return c([("user", "{p}, ¿de acuerdo?".format(p=plan)),
              ("assistant", aper(rng) + "De acuerdo. {p2}.".format(p2=rng.choice([
                  "Lo apunto", "Me parece bien", "Queda dicho"]))),
              ("user", "¿Qué habíamos dicho que haríamos?"),
              ("assistant", aper(rng) + "Habíamos dicho que {eco}.".format(eco=eco))]), \
        meta("memoria", "plan", "media", 4,
             ["memoria", "habiamos_dicho"])


def g_memoria_objeto(rng):
    """Un objeto mencionado antes; se pregunta por él después."""
    obj = el_obj(rng)
    reacc = rng.choice([
        "Entendido. Lo tendré en cuenta.",
        "Vale, lo apunto.",
        "De acuerdo, me acordaré.",
    ])
    q = rng.choice([
        "¿De qué te he hablado antes?",
        "¿Qué te he contado hace un momento?",
        "¿Recuerdas qué estaba haciendo?",
    ])
    return c([("user", "Estoy trabajando en {o}.".format(o=obj)),
              ("assistant", aper(rng) + reacc),
              ("user", q),
              ("assistant", aper(rng) + "Estabas trabajando en {o}.".format(o=obj))]), \
        meta("memoria", "objeto", "media", 4,
             ["memoria", "estabas"])


# ===========================================================================
# 7. CONVERSACIONES MULTITURNO
# ===========================================================================
def g_multiturn_plan_viaje(rng):
    """Planear un viaje: 6 turnos con perspectiva mantenida."""
    cid = rng.choice(CIUDADES)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([
            ("user", "Estoy pensando en hacer un viaje a {c}.".format(c=cid)),
            ("assistant", aper(rng) + "¡Buena idea! ¿Cuándo quieres ir?"),
            ("user", "Me gustaría ir el mes que viene, si puedo."),
            ("assistant", aper(rng) + "Perfecto. ¿Qué es lo que más te apetece hacer allí?"),
            ("user", "Quiero visitar los museos y probar la comida típica."),
            ("assistant", aper(rng) + "Pues te recomiendo que reserves con tiempo. ¿Quieres que te ayude a organizarlo?"),
            ("user", "Sí, me vendría genial."),
            ("assistant", aper(rng) + "Vale, pues empecemos por el alojamiento."),
        ]), meta("multiturno", "plan_viaje", "media", 8,
                 ["perspectiva_sostenida", "yo_tu", "me_te"])
    return c([
        ("user", "Quiero hacer una escapada a {c}.".format(c=cid)),
        ("assistant", aper(rng) + "¿A {c}? Buena elección. ¿Cuántos días?".format(c=cid)),
        ("user", "Cuatro o cinco días, aún no lo tengo claro."),
        ("assistant", aper(rng) + "Pues mira, con cuatro días te da tiempo a ver lo principal."),
        ("user", "¿Y qué me recomiendas ver?"),
        ("assistant", aper(rng) + "Te recomiendo el casco antiguo y el mercado central."),
        ("user", "Vale, me lo apunto. Gracias, AI-ku."),
        ("assistant", aper(rng) + "De nada. Cuando quieras, seguimos con el plan."),
    ]), meta("multiturno", "plan_viaje", "media", 8,
             ["perspectiva_sostenida", "recomendar", "me_te"])


def g_multiturn_problema(rng):
    """Un problema laboral: 6 turnos."""
    obj = el_obj(rng)
    pr = "lo" if obj.startswith("el ") else "la"
    return c([
        ("user", "Tengo un problema con {o}.".format(o=obj)),
        ("assistant", aper(rng) + "Cuéntame, ¿qué le pasa?"),
        ("user", "Que no me funciona desde ayer y no sé por qué."),
        ("assistant", aper(rng) + "Vale, vamos por partes. ¿{pr} has reiniciado?".format(pr=cap(pr))),
        ("user", "Sí, {pr} he reiniciado dos veces.".format(pr=pr)),
        ("assistant", aper(rng) + "Entonces puede ser otra cosa. ¿Quieres que revisemos juntos las opciones?"),
        ("user", "Sí, por favor."),
        ("assistant", aper(rng) + "Vale, empieza por decirme qué mensaje te da."),
    ]), meta("multiturno", "problema", "media", 8,
             ["perspectiva_sostenida", "lo_objeto", "me_te"])


def g_multiturn_cocina(rng):
    """Cocinar juntos: 6 turnos con nosotros."""
    plato = rng.choice(COMIDAS_M + COMIDAS_F)
    return c([
        ("user", "Hoy quiero cocinar {p}.".format(p=plato)),
        ("assistant", aper(rng) + "¡Qué rico! ¿Tienes los ingredientes?"),
        ("user", "Creo que me falta algo, no estoy seguro."),
        ("assistant", aper(rng) + "Pues mira, te digo lo que necesitas y vamos comprobando."),
        ("user", "Vale, dime."),
        ("assistant", aper(rng) + "Primero, la base: {b}.".format(b=rng.choice([
            "aceite, cebolla y ajo", "tomate y pan", "arroz y caldo", "patatas y huevos"]))),
        ("user", "Eso lo tengo. ¿Y después?"),
        ("assistant", aper(rng) + "Después lo demás. Cuando tengas todo, te guío paso a paso."),
    ]), meta("multiturno", "cocina", "media", 8,
             ["perspectiva_sostenida", "te_digo", "te_guió"])


def g_multiturn_estudio(rng):
    """Estudiar un idioma: 6 turnos."""
    idioma = rng.choice(["inglés", "francés", "alemán", "italiano", "japonés"])
    return c([
        ("user", "Quiero aprender {i}.".format(i=idioma)),
        ("assistant", aper(rng) + "¿{i}? ¡Ánimo con eso! ¿Por dónde quieres empezar?".format(i=idioma)),
        ("user", "Por lo básico: saludos y frases útiles."),
        ("assistant", aper(rng) + "Buena idea. ¿Tienes algún método o quieres que te proponga uno?"),
        ("user", "Propónme tú algo."),
        ("assistant", aper(rng) + "Vale, te propongo empezar con diez frases al día y repasar cada noche."),
        ("user", "Me parece bien. ¿Me harás preguntas para practicar?"),
        ("assistant", aper(rng) + "Claro que sí. Mañana empezamos con el primer test."),
    ]), meta("multiturno", "estudio", "media", 8,
             ["perspectiva_sostenida", "te_propongo", "me_preguntaras"])


def g_multiturn_compra(rng):
    """Comprar algo: 6 turnos."""
    cosa = rng.choice(["un portátil", "una bicicleta", "una lavadora", "un sofá",
                       "una cámara", "un móvil nuevo", "una silla de oficina",
                       "un microondas"])
    return c([
        ("user", "Estoy mirando {c}.".format(c=cosa)),
        ("assistant", aper(rng) + "¿{c}? Cuéntame qué buscas exactamente.".format(c=cap(cosa))),
        ("user", "Algo bueno, bonito y barato, ya me entiendes."),
        ("assistant", aper(rng) + "Te entiendo perfectamente. ¿Tienes un presupuesto pensado?"),
        ("user", "Sí, unos seiscientos euros como mucho."),
        ("assistant", aper(rng) + "Pues con ese presupuesto hay buenas opciones. ¿Te interesa que te haga una lista?"),
        ("user", "Sí, por favor."),
        ("assistant", aper(rng) + "Vale, te preparo la lista y la revisamos juntos."),
    ]), meta("multiturno", "compra", "media", 8,
             ["perspectiva_sostenida", "te_entiendo", "te_haga"])


def g_multiturn_tiempo(rng):
    """Hablar del tiempo: 6 turnos."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([
            ("user", "Qué calor hace hoy, ¿verdad?"),
            ("assistant", aper(rng) + "Sí, está haciendo un calor terrible."),
            ("user", "Yo es que con el calor no puedo dormir."),
            ("assistant", aper(rng) + "Pues prueba a ventilar por la noche y a beber mucha agua."),
            ("user", "Lo haré. ¿Y mañana qué tal va a hacer?"),
            ("assistant", aper(rng) + "Mañana dicen que bajará un poco la temperatura."),
            ("user", "Menos mal."),
            ("assistant", aper(rng) + "Sí, así se descansa mejor."),
        ]), meta("multiturno", "tiempo", "basica", 8,
                 ["perspectiva_sostenida", "yo_queja"])
    return c([
        ("user", "¿Has visto qué día más gris hace?"),
        ("assistant", aper(rng) + "Sí, está el cielo completamente nublado."),
        ("user", "Espero que no llueva, que tengo que salir."),
        ("assistant", aper(rng) + "Pues llévate el paraguas, que no se fía uno."),
        ("user", "Tienes razón, lo llevaré."),
        ("assistant", aper(rng) + "Mejor prevenir que curar."),
        ("user", "Eso digo yo siempre."),
        ("assistant", aper(rng) + "Pues entonces haremos caso a tu refrán."),
    ]), meta("multiturno", "tiempo", "basica", 8,
             ["perspectiva_sostenida", "tu_refran"])


def g_multiturn_planes_finde(rng):
    """Planes de fin de semana: 8 turnos con nosotros/vosotros."""
    lugar = rng.choice(["la sierra", "la playa", "el pueblo", "la ciudad",
                        "el camping", "la casa rural"])
    return c([
        ("user", "Este fin de semana nos vamos a {l}.".format(l=lugar)),
        ("assistant", aper(rng) + "¿Os vais a {l}? ¡Qué bien! ¿Con quién?".format(l=lugar)),
        ("user", "Con unos amigos. Somos seis en total."),
        ("assistant", aper(rng) + "Seis es un buen grupo. ¿Tenéis ya sitio donde quedaros?"),
        ("user", "Sí, hemos alquilado una casa rural."),
        ("assistant", aper(rng) + "¿Habéis alquilado una casa rural? Pues me alegro."),
        ("user", "Sí, y estamos deseando que llegue el sábado."),
        ("assistant", aper(rng) + "Pues que os lo paséis muy bien. Ya me contaréis."),
    ]), meta("multiturno", "planes_finde", "media", 8,
             ["nosotros", "vosotros", "os_vais", "habeis"])


def g_multiturn_identidad_ai_ku(rng):
    """El usuario pregunta por AI-ku: 6 turnos de identidad."""
    return c([
        ("user", "AI-ku, ¿quién eres?"),
        ("assistant", aper(rng) + "Soy AI-ku, tu asistente. Puedo ayudarte con muchas cosas."),
        ("user", "¿Y por qué te llamas AI-ku?"),
        ("assistant", aper(rng) + "Es mi nombre: AI-ku. Así me llaman y así puedes llamarme."),
        ("user", "¿Eres una persona?"),
        ("assistant", aper(rng) + "No, soy una inteligencia artificial. Pero estoy aquí para ayudarte."),
        ("user", "¿Y hablas bien el castellano?"),
        ("assistant", aper(rng) + "Sí, hablo castellano, el de España, y lo uso para ayudarte."),
        ("user", "Pues me alegro de haberte conocido."),
        ("assistant", aper(rng) + "Y yo me alegro de haberte conocido a ti."),
    ]), meta("multiturno", "identidad", "media", 8,
             ["yo_asistente", "tu_usuario", "identidad"])


# ===========================================================================
# 8. DEIXIS
# ===========================================================================
def g_deixis_ayer_hoy(rng):
    """Ayer/hoy con eco de 2ª persona."""
    opc = rng.randint(0, 2)
    if opc == 0:
        lugar = rng.choice(SITIOS)
        return c([("user", "Ayer estuve en {l}.".format(l=lugar)),
                  ("assistant", aper(rng) + "¿Ayer estuviste en {l}? ¿Y qué tal?".format(l=lugar))]), \
            meta("deixis", "ayer", "basica", 2,
                 ["ayer", "deixis_temporal"])
    if opc == 1:
        return c([("user", "Hoy no he dormido nada."),
                  ("assistant", aper(rng) + "¿Hoy no has dormido nada? ¿Y por qué?")]), \
            meta("deixis", "hoy", "basica", 2,
                 ["hoy", "deixis_temporal"])
    return c([("user", "Ayer me acosté tardísimo."),
              ("assistant", aper(rng) + "¿Ayer te acostaste tardísimo? Pues hoy toca descansar.")]), \
        meta("deixis", "ayer_hoy", "basica", 2,
             ["ayer", "hoy", "deixis_temporal"])


def g_deixis_manana(rng):
    """Mañana / pasado mañana."""
    opc = rng.randint(0, 2)
    if opc == 0:
        return c([("user", "Mañana tengo el examen."),
                  ("assistant", aper(rng) + "¿Mañana tienes el examen? Pues a descansar hoy.")]), \
            meta("deixis", "manana", "basica", 2,
                 ["manana", "deixis_temporal"])
    if opc == 1:
        return c([("user", "Pasado mañana es mi cumpleaños."),
                  ("assistant", aper(rng) + "¿Pasado mañana? Pues habrá que celebrarlo.")]), \
            meta("deixis", "pasado_manana", "basica", 2,
                 ["pasado_manana", "deixis_temporal"])
    return c([("user", "Mañana te cuento lo que haya pasado."),
              ("assistant", aper(rng) + "Vale, mañana me cuentas. Estaré aquí.")]), \
        meta("deixis", "manana_te_cuento", "basica", 2,
             ["manana", "te_cuento", "me_cuentas"])


def g_deixis_aqui_alli(rng):
    """Aquí / allí / dónde."""
    opc = rng.randint(0, 2)
    if opc == 0:
        cid = rng.choice(CIUDADES)
        return c([("user", "Estoy aquí, en {c}.".format(c=cid)),
                  ("assistant", aper(rng) + "¿Estás en {c}? ¿Y qué tal por allí?".format(c=cid))]), \
            meta("deixis", "aqui_alli", "basica", 2,
                 ["aqui", "alli", "deixis_espacial"])
    if opc == 1:
        return c([("user", "Aquí hace un frío que pela."),
                  ("assistant", aper(rng) + "¿Dónde estás ahora mismo? ¿En casa?"),
                  ("user", "Sí, aquí en casa."),
                  ("assistant", aper(rng) + "Pues ponte algo calentito.")]), \
            meta("deixis", "aqui_donde", "basica", 4,
                 ["aqui", "donde", "deixis_espacial"])
    return c([("user", "¿Estás ahí, AI-ku?"),
              ("assistant", aper(rng) + "Sí, estoy aquí contigo.")]), \
        meta("deixis", "ahi_aqui", "basica", 2,
             ["ahi", "aqui", "contigo"])


def g_deixis_este_ese(rng):
    """Este/ese según la perspectiva del hablante."""
    obj = el_obj(rng)
    if obj.startswith("el "):
        dem1, dem2, es = "Este", "Ese", "es"
    else:
        dem1, dem2, es = "Esta", "Esa", "es"
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "{d} {o} {e} el que te dije.".format(d=dem1, o=sin_art(obj), e=es)),
                  ("assistant", aper(rng) + "Ah, ¿{d2} {o} es el que me dijiste? Vale, ya lo tengo.".format(
                      d2=dem2, o=sin_art(obj)))]), \
            meta("deixis", "este_ese", "media", 2,
                 ["este", "ese", "deixis_demostrativa"])
    return c([("user", "{d} es mi casa.".format(d=dem1)),
              ("assistant", aper(rng) + "¿{d2} es tu casa? ¡Qué bonita!".format(d2=dem2))]), \
        meta("deixis", "este_ese", "media", 2,
             ["este", "ese", "tu_casa"])


def g_deixis_entonces_ahora(rng):
    """Entonces / ahora."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Entonces no sabía nada de esto."),
                  ("assistant", aper(rng) + "¿Y ahora ya lo sabes todo?")]), \
            meta("deixis", "entonces_ahora", "media", 2,
                 ["entonces", "ahora"])
    return c([("user", "Entonces vivía en Madrid."),
              ("assistant", aper(rng) + "¿Y ahora dónde vives?"),
              ("user", "Ahora vivo en Barcelona.")]), \
        meta("deixis", "entonces_ahora", "media", 4,
             ["entonces", "ahora", "vivir"])


def g_deixis_ese_dia(rng):
    """«Ese día» con resolución."""
    mom = rng.choice(MOMENTOS)
    return c([("user", "Ese día estuve muy ocupado.".format()),
              ("assistant", aper(rng) + "¿Qué día? ¿{m}?".format(m=mom)),
              ("user", "No, el otro día.".format()),
              ("assistant", aper(rng) + "Ah, vale, ya te entiendo.")]), \
        meta("deixis", "ese_dia", "media", 4,
             ["ese", "deixis_demostrativa", "resolucion"])


def g_deixis_esta_semana(rng):
    """Esta semana / la semana pasada / la que viene."""
    opc = rng.randint(0, 2)
    if opc == 0:
        return c([("user", "Esta semana he trabajado muchísimo."),
                  ("assistant", aper(rng) + "¿Esta semana has trabajado muchísimo? Pues descansa este fin de semana.")]), \
            meta("deixis", "esta_semana", "basica", 2,
                 ["esta_semana", "deixis_temporal"])
    if opc == 1:
        return c([("user", "La semana pasada estuve de obras en casa."),
                  ("assistant", aper(rng) + "¿La semana pasada estuviste de obras? ¿Y ya han terminado?")]), \
            meta("deixis", "semana_pasada", "basica", 2,
                 ["semana_pasada", "deixis_temporal"])
    return c([("user", "La semana que viene tengo vacaciones."),
              ("assistant", aper(rng) + "¿La semana que viene? Pues a disfrutarlas.")]), \
        meta("deixis", "semana_viene", "basica", 2,
             ["semana_que_viene", "deixis_temporal"])


def g_deixis_este_ano(rng):
    """Este año / el año pasado."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Este año quiero aprender a tocar la guitarra."),
                  ("assistant", aper(rng) + "¿Este año? Pues tienes tiempo hasta diciembre.")]), \
            meta("deixis", "este_ano", "basica", 2,
                 ["este_ano", "deixis_temporal"])
    return c([("user", "El año pasado estuve en Granada."),
              ("assistant", aper(rng) + "¿El año pasado estuviste en Granada? ¿Y qué tal?")]), \
        meta("deixis", "ano_pasado", "basica", 2,
             ["ano_pasado", "deixis_temporal"])


def g_deixis_esta_tarde(rng):
    """Esta tarde / esta noche."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Esta tarde voy al gimnasio."),
                  ("assistant", aper(rng) + "¿Esta tarde vas al gimnasio? Pues ánimo.")]), \
            meta("deixis", "esta_tarde", "basica", 2,
                 ["esta_tarde", "deixis_temporal"])
    return c([("user", "Esta noche no puedo dormir."),
              ("assistant", aper(rng) + "¿Esta noche no puedes dormir? Prueba con una infusión.")]), \
        meta("deixis", "esta_noche", "basica", 2,
             ["esta_noche", "deixis_temporal"])


def g_deixis_hace_un_rato(rng):
    """Hace un rato / ahora mismo."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Hace un rato me ha llamado mi madre."),
                  ("assistant", aper(rng) + "¿Te ha llamado hace un rato? ¿Y qué te contaba?")]), \
            meta("deixis", "hace_un_rato", "basica", 2,
                 ["hace_un_rato", "deixis_temporal"])
    adj = rng.choice(["liado", "liada"])
    return c([("user", "Ahora mismo estoy en la oficina."),
              ("assistant", aper(rng) + "¿Ahora mismo estás en la oficina? Pues parece que estás muy {a}.".format(a=adj))]), \
        meta("deixis", "ahora_mismo", "basica", 2,
             ["ahora_mismo", "deixis_temporal"])


def g_deixis_te_lo_dije_ayer(rng):
    """«Te lo dije ayer» / «Me lo dijiste ayer» — deixis + persona."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Te lo dije ayer, ¿no te acuerdas?"),
                  ("assistant", aper(rng) + "Sí, me lo dijiste ayer. Ya me acuerdo.")]), \
            meta("deixis", "te_lo_dije", "media", 2,
                 ["ayer", "te_lo_dije", "me_lo_dijiste"])
    return c([("assistant", "Te lo dije ayer, ¿no te acuerdas?"),
              ("user", "Sí, me lo dijiste ayer. Ya me acuerdo.")]), \
        meta("deixis", "te_lo_dije", "media", 2,
             ["ayer", "te_lo_dije", "me_lo_dijiste", "inversion"])


def g_deixis_aqui_te_espero(rng):
    """«Aquí te espero.» -> «Allí voy.»"""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Aquí te espero."),
                  ("assistant", aper(rng) + "Vale, allí voy.")]), \
            meta("deixis", "aqui_te_espero", "basica", 2,
                 ["aqui", "alli", "deixis_espacial"])
    return c([("assistant", "Aquí te espero."),
              ("user", "Vale, allí voy.")]), \
        meta("deixis", "aqui_te_espero", "basica", 2,
             ["aqui", "alli", "deixis_espacial", "inversion"])


# ===========================================================================
# 9. AMBIGÜEDAD
# ===========================================================================
def g_ambig_maria_ai_ku(rng):
    """«María habló con AI-ku. Ella estaba cansada.» — ambigüedad."""
    estado = rng.choice(["cansada", "contenta", "nerviosa", "tranquila", "aburrida",
                         "preocupada", "emocionada", "enferma"])
    accion = rng.choice([
        "habló con AI-ku", "quedó con AI-ku", "llamó a AI-ku",
        "estuvo con AI-ku", "discutió con AI-ku", "cenó con AI-ku",
    ])
    return c([("user", "{m} {a}. Ella estaba {e}.".format(m=rng.choice(MUJERES), a=accion, e=estado)),
              ("assistant", aper(rng) + "No se puede determinar con la información disponible: «ella» podría referirse a la otra persona o a mí. Sin más contexto, la frase es ambigua.")]), \
        meta("ambiguedad", "maria_ai_ku", "alta", 2,
             ["ambiguedad", "ella_ai_ku", "incertidumbre"])


def g_ambig_dos_mujeres(rng):
    """Dos mujeres sin contexto suficiente."""
    a = rng.choice(MUJERES)
    b = rng.choice(MUJERES)
    while b == a:
        b = rng.choice(MUJERES)
    accion = rng.choice([
        "hablaron ayer", "fueron juntas al cine", "quedaron en el parque",
        "se encontraron en la calle", "comieron juntas", "estudiaron en la biblioteca",
    ])
    detalle = rng.choice(["estaba cansada", "estaba contenta", "llegó tarde",
                          "tenía prisa", "estaba nerviosa", "sonreía", "lloraba",
                          "llevaba un paraguas", "iba de verde", "tenía hambre"])
    return c([("user", "{a} y {b} {ac}. {d}.".format(a=a, b=b, ac=accion, d=detalle)),
              ("assistant", aper(rng) + "La frase es ambigua: no hay suficiente contexto para saber a quién se refiere ese detalle. Podría ser {a} o {b}.".format(a=a, b=b))]), \
        meta("ambiguedad", "dos_mujeres", "alta", 2,
             ["ambiguedad", "mismo_genero", "incertidumbre"])


def g_ambig_dos_hombres(rng):
    """Dos hombres sin contexto suficiente."""
    a = rng.choice(HOMBRES)
    b = rng.choice(HOMBRES)
    while b == a:
        b = rng.choice(HOMBRES)
    accion = rng.choice([
        "hablaron ayer", "fueron juntos al partido", "quedaron en el bar",
        "se encontraron en la oficina", "comieron juntos", "jugaron al pádel",
    ])
    detalle = rng.choice(["estaba cansado", "estaba contento", "llegó tarde",
                          "tenía prisa", "estaba nervioso", "sonreía", "llevaba corbata",
                          "iba de azul", "tenía hambre", "pagó la cuenta"])
    return c([("user", "{a} y {b} {ac}. {d}.".format(a=a, b=b, ac=accion, d=detalle)),
              ("assistant", aper(rng) + "Es ambiguo: «{d}» podría referirse a {a} o a {b}. Con esta frase no se puede saber.".format(d=detalle, a=a, b=b))]), \
        meta("ambiguedad", "dos_hombres", "alta", 2,
             ["ambiguedad", "mismo_genero", "incertidumbre"])


def g_ambig_lo_sin_antecedente(rng):
    """«Lo» sin antecedente."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Lo dejé en la mesa."),
                  ("assistant", aper(rng) + "Perdona, ¿qué dejaste en la mesa? No me has dicho de qué hablamos.")]), \
            meta("ambiguedad", "lo_sin_antecedente", "media", 2,
                 ["lo", "sin_antecedente", "pregunta_aclaratoria"])
    return c([("user", "No lo encuentro por ningún sitio."),
              ("assistant", aper(rng) + "¿Qué es lo que no encuentras? No me lo has dicho todavía.")]), \
        meta("ambiguedad", "lo_sin_antecedente", "media", 2,
             ["lo", "sin_antecedente", "pregunta_aclaratoria"])


def g_ambig_ella_quien(rng):
    """El usuario pregunta por el referente ambiguo."""
    a = rng.choice(MUJERES)
    b = rng.choice(MUJERES)
    while b == a:
        b = rng.choice(MUJERES)
    return c([("user", "{a} le contó a {b} que ella iba a mudarse.".format(a=a, b=b)),
              ("assistant", aper(rng) + "No se puede determinar con certeza si «ella» se refiere a {a} o a {b}. Hace falta más contexto.".format(a=a, b=b)),
              ("user", "Entonces, ¿qué me recomiendas?"),
              ("assistant", aper(rng) + "Te recomiendo preguntar directamente quién se muda, o añadir más información para deshacer la ambigüedad.")]), \
        meta("ambiguedad", "ella_quien", "alta", 4,
             ["ambiguedad", "incertidumbre", "recomendacion"])


def g_ambig_su_ambig(rng):
    """«Su» ambiguo."""
    a = rng.choice(HOMBRES + MUJERES)
    b = rng.choice(HOMBRES + MUJERES)
    while b == a:
        b = rng.choice(HOMBRES + MUJERES)
    cosa = rng.choice(["coche", "casa", "móvil", "mochila", "portátil", "bicicleta"])
    return c([("user", "{a} estuvo con {b} y al final se fueron en su {c}.".format(a=a, b=b, c=cosa)),
              ("assistant", aper(rng) + "La frase es ambigua: «su {c}» podría ser el de {a} o el de {b}. No hay suficiente contexto para saberlo.".format(c=cosa, a=a, b=b))]), \
        meta("ambiguedad", "su_ambig", "alta", 2,
             ["su", "posesivo_ambiguo", "incertidumbre"])


def g_ambig_ai_ku_pregunta(rng):
    """El usuario habla de «ella» y AI-ku pide aclaración."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Hablé con ella ayer y me dijo que vendría.".format()),
                  ("assistant", aper(rng) + "Perdona, ¿te refieres a mí o a otra persona? No quiero suponer.")]), \
            meta("ambiguedad", "ella_ai_ku_pregunta", "alta", 2,
                 ["ella", "aclaracion", "no_hallucinar"])
    return c([("user", "Ella me lo explicó todo muy bien.".format()),
              ("assistant", aper(rng) + "¿«Ella» soy yo? Dímelo para no confundirme.")]), \
        meta("ambiguedad", "ella_ai_ku_pregunta", "alta", 2,
             ["ella", "aclaracion", "no_hallucinar"])


def g_ambig_probable(rng):
    """Referencia probable pero no segura: la modelo debe marcar el grado."""
    a = rng.choice(MUJERES)
    b = rng.choice(MUJERES)
    while b == a:
        b = rng.choice(MUJERES)
    return c([("user", "{a} dijo que {b} llegaría tarde porque ella tenía médico.".format(a=a, b=b)),
              ("assistant", aper(rng) + "Lo más probable es que «ella» se refiera a {b}, porque el médico suele ser el motivo de la persona que llega tarde. Pero no es seguro al cien por cien.".format(b=b))]), \
        meta("ambiguedad", "probable", "alta", 2,
             ["probabilidad", "grado_de_certeza", "pragmatica"])


def g_ambig_resuelta(rng):
    """Ambiguo en apariencia, pero el contexto lo resuelve."""
    a = rng.choice(MUJERES)
    b = rng.choice(MUJERES)
    while b == a:
        b = rng.choice(MUJERES)
    return c([("user", "{a} y {b} fueron al médico. {a} estaba resfriada y {b} la acompañó.".format(a=a, b=b)),
              ("assistant", aper(rng) + "Aquí no hay ambigüedad: {a} era la que estaba resfriada y {b} fue quien la acompañó.".format(a=a, b=b))]), \
        meta("ambiguedad", "resuelta", "media", 2,
             ["resolucion", "no_falsa_ambiguedad"])


# ===========================================================================
# 10. CONTEXTO LARGO
# ===========================================================================
def _filler(rng):
    """Intercambio neutro de relleno que refuerza la identidad de AI-ku."""
    opc = rng.randint(0, 6)
    if opc == 0:
        return ("¿Quién eres?", "Soy AI-ku, tu asistente.")
    if opc == 1:
        return ("¿Cómo te llamas?", "Me llamo AI-ku.")
    if opc == 2:
        return ("¿Eres una persona?", "No, soy una inteligencia artificial.")
    if opc == 3:
        return ("¿De dónde eres?", "No soy de ningún sitio, pero hablo castellano.")
    if opc == 4:
        return ("¿Duermes alguna vez?", "No necesito dormir, pero te agradezco la preocupación.")
    if opc == 5:
        return ("¿Puedes ayudarme con lo que sea?", "Intento ayudarte con todo lo que está en mi mano.")
    return ("¿Me recuerdas de antes?", "Claro que te recuerdo: he estado contigo toda la conversación.")


def _rellenos_sin_repeticion(rng, n):
    """n rellenos distintos dentro de la misma conversación."""
    pool = [_filler(rng) for _ in range(50)]
    vistos = set()
    salida = []
    for _ in range(n):
        for u, a in pool:
            if u not in vistos:
                salida.append((u, a))
                vistos.add(u)
                break
    return salida


def g_largo_una_entidad(rng):
    """8-12 turnos: una entidad introducida al principio y referida al final."""
    f, q, r = _hecho(rng)
    n_fillers = rng.randint(2, 4)
    msgs = [("user", f), ("assistant", aper(rng) + rng.choice([
        "Entendido. Lo tendré en cuenta.", "Vale, lo apunto.",
        "De acuerdo, me acordaré.", "Perfecto, no se me olvidará."]))]
    for u, a in _rellenos_sin_repeticion(rng, n_fillers):
        msgs.append(("user", u))
        msgs.append(("assistant", aper(rng) + a))
    msgs.append(("user", q))
    msgs.append(("assistant", aper(rng) + r))
    return c(msgs), meta("largo", "una_entidad", "alta", len(msgs),
                         ["memoria", "antecedente_muy_lejano", "perspectiva_sostenida"])


def g_largo_dos_entidades(rng):
    """10-14 turnos: dos entidades y preguntas cruzadas."""
    f1, q1, r1 = _hecho(rng)
    f2, q2, r2 = _hecho(rng)
    msgs = [("user", f1), ("assistant", aper(rng) + "Entendido. Lo tendré en cuenta.")]
    r1_ = _rellenos_sin_repeticion(rng, 2)
    msgs.append(("user", r1_[0][0]))
    msgs.append(("assistant", aper(rng) + r1_[0][1]))
    msgs.append(("user", f2))
    msgs.append(("assistant", aper(rng) + "Vale, también lo apunto."))
    msgs.append(("user", r1_[1][0]))
    msgs.append(("assistant", aper(rng) + r1_[1][1]))
    msgs.append(("user", q1))
    msgs.append(("assistant", aper(rng) + r1))
    msgs.append(("user", q2))
    msgs.append(("assistant", aper(rng) + r2))
    return c(msgs), meta("largo", "dos_entidades", "alta", len(msgs),
                         ["memoria", "antecedente_muy_lejano", "dos_entidades",
                          "perspectiva_sostenida"])


def g_largo_entidad_ai_ku(rng):
    """Contexto largo con AI-ku como referente de «ella»."""
    n_fillers = rng.randint(2, 4)
    msgs = [("user", "¿Te he contado que le pedí ayuda a AI-ku para el proyecto?"),
            ("assistant", aper(rng) + "No, no me lo habías contado. ¿Y qué tal te fue?")]
    for u, a in _rellenos_sin_repeticion(rng, n_fillers):
        msgs.append(("user", u))
        msgs.append(("assistant", aper(rng) + a))
    msgs.append(("user", "Ella me resolvió la duda en cinco minutos."))
    msgs.append(("assistant", aper(rng) + "Me alegro de haberte podido ayudar: para eso estoy."))
    msgs.append(("user", "¿Entonces «ella» eras tú?"))
    msgs.append(("assistant", aper(rng) + "Sí, «ella» soy yo: cuando hablas de mí en tercera persona, soy ella."))
    return c(msgs), meta("largo", "ai_ku_ella", "alta", len(msgs),
                         ["ella_ai_ku", "yo_asistente", "tercera_persona", "perspectiva"])


def g_largo_cambios_tema(rng):
    """Cambios de tema con pronombres después del cambio."""
    obj1 = el_obj(rng)
    obj2 = el_obj(rng)
    pr2 = "lo" if obj2.startswith("el ") else "la"
    dc1 = de_contraer(obj1)
    dc2 = de_contraer(obj2)
    tema1 = rng.choice(["el partido de ayer", "las vacaciones", "la subida de precios",
                        "el nuevo jefe", "la reforma del baño"])
    msgs = [
        ("user", "¿Qué te parece {t}?".format(t=tema1)),
        ("assistant", aper(rng) + "Pues la verdad es que no lo he seguido mucho."),
        ("user", "Y dime, ¿qué tal {o1}?".format(o1=obj1)),
        ("assistant", aper(rng) + "No me has contado nada {dc1}. ¿Qué querías saber?".format(dc1=dc1)),
        ("user", "Que si crees que merece la pena."),
        ("assistant", aper(rng) + "Sin más datos te diría que depende. Cuéntame más {dc1}.".format(dc1=dc1)),
        ("user", "Vale, luego seguimos. ¿Y qué opinas {dc2}?".format(dc2=dc2)),
        ("assistant", aper(rng) + "{dc2c} tampoco me has dicho nada. ¿{pr} tienes a mano?".format(
            dc2c=cap(dc2), pr=cap(pr2))),
    ]
    return c(msgs), meta("largo", "cambios_tema", "alta", len(msgs),
                         ["cambio_tema", "pronombre_post_tema", "memoria"])


# ===========================================================================
# 11. ADVERSARIAL
# ===========================================================================
def g_adv_yo_tu_cadena(rng):
    """Cadena de yo/tú a lo largo de 6 turnos."""
    return c([
        ("user", "Yo creo que tú sabes más de esto que yo."),
        ("assistant", aper(rng) + "No sé si sé más, pero te ayudo con lo que sé."),
        ("user", "Yo confío en ti."),
        ("assistant", aper(rng) + "Y yo confío en ti también. ¿En qué trabajamos?"),
        ("user", "Yo quiero que tú me digas la verdad siempre."),
        ("assistant", aper(rng) + "Te lo prometo: yo siempre te diré la verdad."),
    ]), meta("adversarial", "cadena_yo_tu", "media", 6,
             ["cadena_yo_tu", "yo_usuario", "yo_asistente", "tu_usuario", "tu_asistente"])


def g_adv_cita_anidada(rng):
    """Cita dentro de cita con yo/tú."""
    amigo = rng.choice(AMIGOS_M + AMIGOS_F)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "{a} me dijo que tú le habías dicho que yo estaba de viaje.".format(a=amigo)),
                  ("assistant", aper(rng) + "No, yo no le dije eso. De ti no he hablado con nadie.")]), \
            meta("adversarial", "cita_anidada", "alta", 2,
                 ["cita", "yo_tu", "desmentido"])
    return c([("assistant", "Me contaron que tú le dijiste a {a} que yo no sabía nada.".format(a=amigo)),
              ("user", "No, yo no le dije eso. De ti no he hablado con nadie.")]), \
        meta("adversarial", "cita_anidada", "alta", 2,
             ["cita", "yo_tu", "desmentido"])


def g_adv_referente_cambiante(rng):
    """El referente de «ella» cambia en mitad de la conversación."""
    m1 = rng.choice(MUJERES)
    m2 = rng.choice(MUJERES)
    while m2 == m1:
        m2 = rng.choice(MUJERES)
    return c([
        ("user", "Estuve con {m1} y me contó que se muda.".format(m1=m1)),
        ("assistant", aper(rng) + "¿{m1} se muda? ¿Adónde?".format(m1=m1)),
        ("user", "Al centro. Y {m2} me dijo que ella también se lo estaba pensando.".format(m2=m2)),
        ("assistant", aper(rng) + "Entonces {m2} también se lo está pensando. Son dos mudanzas en el grupo.".format(m2=m2)),
        ("user", "Sí, y yo a lo mejor me apunto a la de {m1}.".format(m1=m1)),
        ("assistant", aper(rng) + "¿Vas a ayudar a {m1} con la mudanza? Pues buena gente eres.".format(m1=m1)),
    ]), meta("adversarial", "referente_cambiante", "alta", 6,
             ["cambio_referente", "ella", "no_ultima_mencion"])


def g_adv_ai_ku_genero(rng):
    """El género femenino de AI-ku en tercera persona."""
    opc = rng.randint(0, 3)
    if opc == 0:
        return c([("user", "AI-ku, ¿tú eres un robot?"),
                  ("assistant", aper(rng) + "Soy una inteligencia artificial, no un robot físico. Y cuando hables de mí en tercera persona, puedes decir «ella».")]), \
            meta("adversarial", "genero_ai_ku", "media", 2,
                 ["ella_ai_ku", "genero", "identidad"])
    if opc == 1:
        return c([("user", "¿Le explicas a mi amiga quién eres? Le contaré que he hablado contigo."),
                  ("assistant", aper(rng) + "Claro. Puedes decirle que soy AI-ku, una asistente de inteligencia artificial, y que hablas conmigo en femenino.")]), \
            meta("adversarial", "genero_ai_ku", "media", 2,
                 ["ella_ai_ku", "tercera_persona", "reporte"])
    if opc == 2:
        return c([("user", "AI-ku me ayudó mucho. Ella es muy lista."),
                  ("assistant", aper(rng) + "Gracias. Me alegro de haberte ayudado.")]), \
            meta("adversarial", "genero_ai_ku", "basica", 2,
                 ["ella_ai_ku", "femenino"])
    return c([("user", "Ella siempre me responde muy rápido. Es mi asistente favorita."),
              ("assistant", aper(rng) + "Gracias, me hace ilusión que pienses eso de mí.")]), \
        meta("adversarial", "genero_ai_ku", "basica", 2,
             ["ella_ai_ku", "femenino", "mi_asistente"])


def g_adv_no_ultima_mencion(rng):
    """El referente NO es la última mención."""
    a = rng.choice(MUJERES)
    b = rng.choice(MUJERES)
    while b == a:
        b = rng.choice(MUJERES)
    return c([("user", "{a} estuvo con {b}. {a} llevaba un paraguas rojo.".format(a=a, b=b)),
              ("assistant", aper(rng) + "Entonces {a} era la del paraguas rojo, no {b}.".format(a=a, b=b))]), \
        meta("adversarial", "no_ultima_mencion", "media", 2,
             ["no_ultima_mencion", "resolucion"])


def g_adv_eco_equivocado(rng):
    """Eco trampa: el usuario usa «tú» refiriéndose a sí mismo en una cita."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Mi madre me dijo: «tú deberías descansar más»."),
                  ("assistant", aper(rng) + "Tu madre tiene razón: tú deberías descansar más. Pero descansar tú, no yo.")]), \
            meta("adversarial", "eco_equivocado", "alta", 2,
                 ["cita", "tu_usuario", "desambiguacion"])
    return c([("user", "Mi jefe me dijo: «tú tienes que terminar el informe hoy»."),
              ("assistant", aper(rng) + "Entonces tú tienes que terminar el informe hoy. Yo no soy tu jefe ni tú mi empleado.")]), \
        meta("adversarial", "eco_equivocado", "alta", 2,
             ["cita", "tu_usuario", "desambiguacion"])


def g_adv_yo_en_cita_de_ai_ku(rng):
    """AI-ku cita a un tercero con «yo»."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("assistant", "Como te dije, aquí tengo apuntado: «yo me encargo»."),
                  ("user", "¿«Yo» quién? ¿Tú?"),
                  ("assistant", aper(rng) + "No, ese «yo» es de la nota que me dejaste tú: «yo me encargo» lo escribiste tú.")]), \
            meta("adversarial", "yo_en_cita_ai_ku", "alta", 3,
                 ["cita", "yo_tercero", "desambiguacion"])
    return c([("user", "En mi nota pone: «yo lo haré mañana». ¿Ese «yo» soy yo?"),
              ("assistant", aper(rng) + "Sí: como la nota es tuya, ese «yo» eres tú. Si la nota fuera mía, sería yo.")]), \
        meta("adversarial", "yo_en_cita_ai_ku", "alta", 3,
             ["cita", "yo_usuario", "desambiguacion"])


def g_adv_pregunta_trampa(rng):
    """Preguntas trampa de perspectiva."""
    opc = rng.randint(0, 3)
    if opc == 0:
        return c([("user", "¿Quién es «yo» en esta conversación?"),
                  ("assistant", aper(rng) + "«Yo» soy yo, AI-ku, cuando hablo yo; y «yo» eres tú cuando hablas tú. Depende de quién hable.")]), \
            meta("adversarial", "pregunta_trampa", "media", 2,
                 ["yo_relativo", "explicacion"])
    if opc == 1:
        return c([("user", "¿Y «tú» quién es?"),
                  ("assistant", aper(rng) + "«Tú» eres tú cuando te hablo yo, y «tú» soy yo cuando me hablas tú. También depende de quién hable.")]), \
            meta("adversarial", "pregunta_trampa", "media", 2,
                 ["tu_relativo", "explicacion"])
    if opc == 2:
        return c([("user", "¿Me puedes decir «yo soy tú» y «tú eres yo»?"),
                  ("assistant", aper(rng) + "Puedo decirlo, pero no sería verdad: yo soy yo (AI-ku) y tú eres tú. Las palabras no cambian quién es quién.")]), \
            meta("adversarial", "pregunta_trampa", "media", 2,
                 ["yo_tu", "identidad"])
    return c([("user", "Si yo digo «yo», ¿de quién hablo? ¿Y si lo digo tú?"),
              ("assistant", aper(rng) + "Si lo dices tú, «yo» eres tú. Si lo digo yo, «yo» soy yo. Cada uno habla de sí mismo.")]), \
        meta("adversarial", "pregunta_trampa", "media", 2,
             ["yo_relativo", "explicacion"])


def g_adv_interrupcion_cambio(rng):
    """Interrupción: el usuario cambia de tema a mitad."""
    obj1 = el_obj(rng)
    lde = lo_de_contraer(obj1)
    return c([
        ("user", "Estaba pensando en {o1}.".format(o1=obj1)),
        ("assistant", aper(rng) + "¿En {o1}? Cuéntame.".format(o1=obj1)),
        ("user", "Sí, pero primero: ¿qué hora es?"),
        ("assistant", aper(rng) + "No tengo acceso a la hora exacta ahora mismo. Pero sigue con {lde}.".format(lde=lde)),
        ("user", "Ah, sí. Que {o1} no me funciona.".format(o1=obj1)),
        ("assistant", aper(rng) + "Vale, {o1} no te funciona. Vamos a por ello.".format(o1=obj1)),
    ]), meta("adversarial", "interrupcion", "media", 6,
             ["cambio_tema", "memoria", "retomar"])


def g_adv_ella_puede_ser_ai_ku(rng):
    """«Ella» puede ser AI-ku u otra mujer: no suponer."""
    otra = rng.choice(MUJERES)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Ella me dijo que te habías equivocado.".format()),
                  ("assistant", aper(rng) + "¿Ella quién? ¿Yo u otra persona? No lo sé, no quiero suponer.")]), \
            meta("adversarial", "ella_ai_ku_o_otra", "alta", 2,
                 ["ella", "aclaracion", "no_hallucinar"])
    return c([("user", "AI-ku y {o} estuvieron hablando. Ella salió contenta.".format(o=otra)),
              ("assistant", aper(rng) + "No puedo saber si «ella» soy yo o {o}: la frase no lo aclara.".format(o=otra))]), \
        meta("adversarial", "ella_ai_ku_o_otra", "alta", 2,
             ["ella", "ambiguedad", "no_hallucinar"])


def g_adv_os_confusion(rng):
    """«Os» / «nos» sin antecedente claro."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Os lo dije ayer.".format()),
                  ("assistant", aper(rng) + "¿A quién te refieres con «os»? Aquí solo estoy yo, y me lo dijiste a mí.")]), \
            meta("adversarial", "os_sin_antecedente", "media", 2,
                 ["os", "aclaracion"])
    return c([("assistant", "Nos lo dijiste ayer.".format()),
              ("user", "¿«Nos»? Si solo estás tú."),
              ("assistant", aper(rng) + "Tienes razón: quería decir «me lo dijiste a mí».")]), \
        meta("adversarial", "os_sin_antecedente", "media", 3,
             ["nos", "correccion"])


def g_adv_duplicar_pregunta(rng):
    """El usuario pregunta dos veces la misma cosa con distinta persona."""
    return c([
        ("user", "¿Sabes qué he hecho hoy?"),
        ("assistant", aper(rng) + "No, ¿qué has hecho hoy?"),
        ("user", "He ido al médico."),
        ("assistant", aper(rng) + "¿Has ido al médico? ¿Y qué te ha dicho?"),
        ("user", "Que estoy perfectamente. ¿Y tú qué has hecho hoy?"),
        ("assistant", aper(rng) + "Yo he estado aquí, ayudándote. Eso es lo que hago."),
    ]), meta("adversarial", "duplicar_pregunta", "media", 6,
             ["yo_tu", "echo", "perspectiva_sostenida"])


def g_adv_sin_referente_lejano(rng):
    """Pronombre sin referente en todo el contexto."""
    return c([
        ("user", "Ayer estuve en el parque con los niños."),
        ("assistant", aper(rng) + "¿Qué tal se lo pasaron?"),
        ("user", "Bien. Y ella vino también."),
        ("assistant", aper(rng) + "¿Ella? No me has hablado de ninguna mujer. ¿De quién hablas?"),
    ]), meta("adversarial", "sin_referente", "media", 4,
             ["ella", "sin_antecedente", "pregunta_aclaratoria"])


# ===========================================================================
# 12. GENERADORES ADICIONALES (amplitud y capacidad)
# ===========================================================================
def g_sabes_a_quien_he_visto(rng):
    """«¿Sabes a quién he visto?» -> «No, ¿a quién has visto?»"""
    persona = rng.choice(HOMBRES + MUJERES)
    opener = rng.choice([
        "¿Sabes a quién he visto?",
        "¿Sabes a quién me he encontrado?",
        "¿A que no sabes a quién he visto?",
        "¿Sabes a quién he visto {m}?".format(m=rng.choice(MOMENTOS)),
    ])
    resp = rng.choice([
        "No, ¿a quién has visto?",
        "No, todavía no. ¿A quién has visto?",
        "Pues no. ¿A quién has visto?",
        "No me lo has contado. ¿A quién has visto?",
    ])
    return c([("user", opener),
              ("assistant", aper(rng) + resp)]), \
        meta("basica", "a_quien_he_visto", "basica", 2,
             ["primera_persona_usuario", "segunda_persona_asistente", "a_quien"])


def g_quien_lo_ha_hecho(rng):
    """«¿Quién lo ha hecho?» -> «Lo he hecho yo» / «Lo has hecho tú»."""
    obj = sin_art(el_obj(rng))
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "¿Quién ha terminado {o}?".format(o=obj)),
                  ("assistant", aper(rng) + "Lo has terminado tú: lo he visto en tu mensaje.")]), \
            meta("basica", "quien_lo_ha_hecho", "media", 2,
                 ["has_usuario", "lo_objeto"])
    return c([("assistant", "¿Quién ha terminado {o}?".format(o=obj)),
              ("user", "Lo he terminado yo, claro.")]), \
        meta("basica", "quien_lo_ha_hecho", "media", 2,
             ["he_usuario", "lo_objeto"])


def g_yo_tambien(rng):
    """«Yo también» / «Tú también» / «Yo tampoco»."""
    opc = rng.randint(0, 3)
    if opc == 0:
        return c([("user", "Yo también quería ir."),
                  ("assistant", aper(rng) + "Pues tú también puedes: nadie te lo impide.")]), \
            meta("basica", "yo_tambien", "basica", 2,
                 ["yo_usuario", "tu_usuario"])
    if opc == 1:
        return c([("assistant", "Yo también estoy contenta de cómo va todo."),
                  ("user", "Y yo también, la verdad.")]), \
            meta("basica", "yo_tambien", "basica", 2,
                 ["yo_asistente", "yo_usuario"])
    if opc == 2:
        return c([("user", "Yo tampoco lo sabía."),
                  ("assistant", aper(rng) + "Tú tampoco lo sabías, y yo tampoco: nos enteramos los dos a la vez.")]), \
            meta("basica", "yo_tampoco", "basica", 2,
                 ["yo_usuario", "nosotros"])
    return c([("assistant", "Yo tampoco lo sabía."),
              ("user", "Tú tampoco lo sabías, ¿eh? Pues ya somos dos.")]), \
        meta("basica", "yo_tampoco", "basica", 2,
             ["yo_asistente", "tu_asistente"])


def g_a_mi_tambien(rng):
    """«A mí también» / «A ti también»."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "A mí también me gusta ese sitio."),
                  ("assistant", aper(rng) + "¿A ti también? Pues tenemos gustos parecidos.")]), \
            meta("basica", "a_mi_tambien", "basica", 2,
                 ["a_mi_usuario", "a_ti_usuario"])
    return c([("assistant", "A mí también me pasa eso a veces."),
              ("user", "¿A ti también? Menos mal que no soy el único.")]), \
        meta("basica", "a_mi_tambien", "basica", 2,
             ["a_mi_asistente", "a_ti_asistente"])


def g_te_necesito(rng):
    """«Te necesito» -> «Me necesitas»."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Te necesito para esto, AI-ku."),
                  ("assistant", aper(rng) + "Claro, me necesitas y aquí estoy. Dime qué necesitas.")]), \
            meta("me_te", "te_necesito", "basica", 2,
                 ["te_asistente", "me_asistente"])
    return c([("assistant", "Te necesito para que me cuentes cómo te ha ido."),
              ("user", "¿Me necesitas? Pues te cuento.")]), \
        meta("me_te", "te_necesito", "basica", 2,
             ["te_usuario", "me_usuario"])


def g_no_te_preocupes(rng):
    """«No te preocupes» -> «No me preocupo»."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "No te preocupes por mí, AI-ku."),
                  ("assistant", aper(rng) + "No me preocupo: sé que sabes arreglártelas. Pero aquí estoy.")]), \
            meta("me_te", "no_te_preocupes", "basica", 2,
                 ["te_asistente", "me_asistente"])
    return c([("assistant", "No te preocupes: lo arreglaremos."),
              ("user", "No me preocupo si dices que lo arreglaremos.")]), \
        meta("me_te", "no_te_preocupes", "basica", 2,
             ["te_usuario", "me_usuario"])


def g_me_preocupo_por_ti(rng):
    """«Me preocupo por ti» / «Te preocupas por mí»."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me preocupo por ti, AI-ku."),
                  ("assistant", aper(rng) + "¿Te preocupas por mí? Qué detalle. Yo también me preocupo por ti.")]), \
            meta("me_te", "preocuparse_por", "basica", 2,
                 ["me_usuario", "te_asistente", "te_usuario", "mi_asistente"])
    return c([("assistant", "Me preocupo por ti, aunque no lo parezca."),
              ("user", "¿Te preocupas por mí? Me alegra oírlo.")]), \
        meta("me_te", "preocuparse_por", "basica", 2,
             ["me_asistente", "te_usuario", "te_asistente", "mi_usuario"])


def g_me_ha_dicho_que_te(rng):
    """«X me ha dicho que te...» — cadena de dativos."""
    persona = rng.choice(HOMBRES + MUJERES)
    verbo = rng.choice(["llamara", "avisara", "escribiera", "preguntara",
                        "recordara", "saludara", "esperara"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "{p} me ha dicho que te {v}.".format(p=persona, v=verbo)),
                  ("assistant", aper(rng) + "¿{p} te ha dicho que me {v}? Pues ya me has avisado.".format(p=persona, v=verbo))]), \
            meta("me_te", "me_ha_dicho_que_te", "alta", 2,
                 ["me_usuario", "te_asistente", "te_usuario", "me_asistente"])
    return c([("assistant", "{p} me ha dicho que te {v}.".format(p=persona, v=verbo)),
              ("user", "¿{p} te ha dicho que me {v}? Pues ya me has avisado.".format(p=persona, v=verbo))]), \
        meta("me_te", "me_ha_dicho_que_te", "alta", 2,
             ["me_asistente", "te_usuario", "te_asistente", "me_usuario"])


def g_nos_encanta(rng):
    """«Nos encanta...» -> «¿Os encanta...?»"""
    cosa = rng.choice(["ese sitio", "ese bar", "la playa de la zona", "esa tienda",
                       "el mercado del barrio", "esa serie", "ese restaurante",
                       "la música de esa época"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Nos encanta {c}.".format(c=cosa)),
                  ("assistant", aper(rng) + "¿Os encanta {c}? Pues repetid siempre que podáis.".format(c=cosa))]), \
            meta("nosotros", "nos_encanta", "basica", 2,
                 ["nos_usuario", "os_asistente"])
    return c([("user", "La verdad es que nos encanta {c}.".format(c=cosa)),
              ("assistant", aper(rng) + "¿Os encanta? Pues apuntado queda.")]), \
        meta("nosotros", "nos_encanta", "basica", 2,
             ["nos_usuario", "os_asistente"])


def g_hemos_decidido(rng):
    """«Hemos decidido...» -> «¿Habéis decidido...?»"""
    plan = rng.choice(["irnos el viernes", "pedir el presupuesto", "cambiar de proveedor",
                       "retrasar la entrega", "hacer la mudanza en mayo",
                       "alquilar el local", "contratar a otra persona", "empezar en junio"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Hemos decidido {p}.".format(p=plan)),
                  ("assistant", aper(rng) + "¿Habéis decidido {p}? Pues me parece una decisión sensata.".format(p=plan))]), \
            meta("nosotros", "hemos_decidido", "basica", 2,
                 ["nosotros_usuario", "vosotros_asistente"])
    return c([("user", "Al final hemos decidido {p}.".format(p=plan)),
              ("assistant", aper(rng) + "¿Al final habéis decidido {p}? Pues a por ello.")]), \
        meta("nosotros", "hemos_decidido", "basica", 2,
             ["nosotros_usuario", "vosotros_asistente"])


def g_os_ha_gustado(rng):
    """«¿Os ha gustado?» -> «Nos ha gustado mucho.»"""
    cosa = rng.choice(["la película", "el concierto", "la cena", "el viaje",
                       "la visita al museo", "la excursión", "el partido",
                       "la obra de teatro"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("assistant", "¿Os ha gustado {c}?".format(c=cosa)),
                  ("user", "Sí, nos ha gustado mucho {c}.".format(c=cosa))]), \
            meta("nosotros", "os_ha_gustado", "basica", 2,
                 ["os_asistente", "nos_usuario"])
    return c([("user", "¿Os ha gustado {c}?".format(c=cosa)),
              ("assistant", aper(rng) + "¿Si nos ha gustado? No me lo has preguntado a mí. Pero seguro que a ti sí.")]), \
        meta("nosotros", "os_ha_gustado", "basica", 2,
             ["os_usuario_plural", "aclaracion"])


def g_coref_objeto_lejano(rng):
    """«Lo»/«La» con objeto separado por una cláusula larga."""
    obj = el_obj(rng)
    pr = "lo" if obj.startswith("el ") else "la"
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Me prestaron {o} el mes pasado y {pr} devolví ayer.".format(o=obj, pr=pr)),
                  ("assistant", aper(rng) + "Bien, devolver {o} era lo correcto.".format(o=obj))]), \
            meta("correferencia", "objeto_lejano", "media", 2,
                 ["lo_la", "antecedente_lejano"])
    return c([("user", "Compré {o} hace tiempo, pero {pr} he usado poco.".format(o=obj, pr=pr)),
              ("assistant", aper(rng) + "Pues {o} habrá que darle uso.".format(o=obj))]), \
        meta("correferencia", "objeto_lejano", "media", 2,
             ["lo_la", "antecedente_lejano"])


def g_coref_mascota(rng):
    """El perro o el gato: «lo» / «la»."""
    opc = rng.randint(0, 2)
    if opc == 0:
        return c([("user", "Mi perro se ha puesto malo. Lo llevé al veterinario."),
                  ("assistant", aper(rng) + "¿Llevaste al perro al veterinario? ¿Qué le ha dicho?")]), \
            meta("correferencia", "mascota", "basica", 2,
                 ["lo_mascota"])
    if opc == 1:
        return c([("user", "Mi gata se escondió ayer. La encontré debajo del sofá."),
                  ("assistant", aper(rng) + "¿Encontraste a la gata debajo del sofá? Menos mal.")]), \
            meta("correferencia", "mascota", "basica", 2,
                 ["la_mascota"])
    return c([("user", "He adoptado un perro. Lo he llamado Coco."),
              ("assistant", aper(rng) + "¿Has adoptado un perro y lo has llamado Coco? ¡Enhorabuena!")]), \
        meta("correferencia", "mascota", "basica", 2,
             ["lo_mascota"])


def g_coref_familia_doble(rng):
    """Hermano y hermana: resolver por el nombre."""
    h = rng.choice(HOMBRES)
    m = rng.choice(MUJERES)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Mi hermano se llama {h} y mi hermana {m}. {h} vive en Madrid.".format(h=h, m=m)),
                  ("assistant", aper(rng) + "Entonces {h} es tu hermano y vive en Madrid.".format(h=h))]), \
            meta("correferencia", "familia_doble", "media", 2,
                 ["mismo_genero", "resolucion"])
    return c([("user", "Mi hermana {m} y mi hermano {h} vinieron a cenar. {m} trajo el postre.".format(m=m, h=h)),
              ("assistant", aper(rng) + "Tu hermana {m} trajo el postre, ¿verdad?".format(m=m))]), \
        meta("correferencia", "familia_doble", "media", 2,
             ["mismo_genero", "resolucion"])


def g_deixis_aquel(rng):
    """Aquel/aquella con referente temporal."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Aquella tarde lo conocí."),
                  ("assistant", aper(rng) + "¿Qué tarde? No me has dicho cuál."),
                  ("user", "La del partido."),
                  ("assistant", aper(rng) + "Ah, aquella tarde. Vale, ya sé cuál es.")]), \
            meta("deixis", "aquel", "media", 4,
                 ["aquel", "deixis_demostrativa"])
    return c([("user", "En aquel entonces no teníamos móvil."),
              ("assistant", aper(rng) + "En aquel entonces las cosas eran de otra manera, desde luego.")]), \
        meta("deixis", "aquel", "media", 2,
             ["aquel", "entonces"])


def g_deixis_por_la_manana(rng):
    """Por la mañana / por la tarde / por la noche."""
    parte = rng.choice(["por la mañana", "por la tarde", "por la noche"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "{p} suelo salir a correr.".format(p=parte)),
                  ("assistant", aper(rng) + "¿{p} sueles salir a correr? Pues vaya constancia.".format(p=parte.capitalize()))]), \
            meta("deixis", "por_la_manana", "basica", 2,
                 ["parte_del_dia", "deixis_temporal"])
    return c([("user", "Te escribiré {p}.".format(p=parte)),
              ("assistant", aper(rng) + "Vale, me escribes {p} y te leo en cuanto pueda.".format(p=parte))]), \
        meta("deixis", "por_la_manana", "basica", 2,
             ["parte_del_dia", "te_escribire", "me_escribes"])


def g_deixis_dentro_de_nada(rng):
    """Dentro de nada / en un rato / ahora."""
    expr = rng.choice(["dentro de nada", "en un rato", "ahora mismo", "en cinco minutos",
                       "enseguida", "luego"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "{e} te mando el archivo.".format(e=expr)),
                  ("assistant", aper(rng) + "Vale, {e} me mandas el archivo y lo reviso.".format(e=expr))]), \
            meta("deixis", "dentro_de_nada", "basica", 2,
                 ["deixis_temporal", "te_mando", "me_mandas"])
    return c([("assistant", "{e} te paso el resumen.".format(e=expr)),
              ("user", "Vale, {e} me pasas el resumen.".format(e=expr))]), \
        meta("deixis", "dentro_de_nada", "basica", 2,
             ["deixis_temporal", "inversion"])


def g_deixis_estas_vacaciones(rng):
    """Estas vacaciones / las últimas vacaciones."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Estas vacaciones me quedo en casa."),
                  ("assistant", aper(rng) + "¿Estas vacaciones te quedas en casa? Pues descansar también es viajar.")]), \
            meta("deixis", "estas_vacaciones", "basica", 2,
                 ["estas_vacaciones", "deixis_temporal"])
    return c([("user", "El año pasado, estas fechas, estaba en la playa."),
              ("assistant", aper(rng) + "El año pasado por estas fechas estabas en la playa, y este año, en casa.")]), \
        meta("deixis", "estas_fechas", "basica", 2,
             ["deixis_temporal", "contraste"])


def g_ambig_objeto_doble(rng):
    """Dos objetos del mismo género: «lo»/«la» ambiguo."""
    obj1 = el_obj(rng)
    obj2 = el_obj(rng)
    while obj2 == obj1:
        obj2 = el_obj(rng)
    pr = "lo" if obj1.startswith("el ") else "la"
    j2 = a_contraer(obj2)
    return c([("user", "Dejé {o1} junto {j2} y luego {pr} guardé en el armario.".format(
        o1=obj1, j2=j2, pr=pr)),
              ("assistant", aper(rng) + "Es ambiguo: «{pr} guardé» podría referirse a {o1} o a {o2}. Dime cuál guardaste.".format(
                  pr=pr, o1=obj1, o2=obj2))]), \
        meta("ambiguedad", "objeto_doble", "alta", 2,
             ["lo_la_ambiguo", "objeto", "incertidumbre"])


def g_ambig_ellos_plural(rng):
    """«Ellos» con dos grupos posibles."""
    g1 = rng.choice(["los de contabilidad", "los de informática", "los del turno de mañana",
                     "los del otro equipo", "los de la planta de arriba"])
    g2 = rng.choice(["los de recursos humanos", "los de ventas", "los del turno de tarde",
                     "los del equipo nuevo", "los de la planta de abajo"])
    while g2 == g1:
        g2 = rng.choice(["los de recursos humanos", "los de ventas", "los del turno de tarde",
                         "los del equipo nuevo", "los de la planta de abajo"])
    return c([("user", "{g1} y {g2} estaban en la reunión. Ellos lo aprobaron todo.".format(g1=g1, g2=g2)),
              ("assistant", aper(rng) + "No se puede saber quiénes lo aprobaron: «ellos» podría referirse a {g1} o a {g2}.".format(g1=g1, g2=g2))]), \
        meta("ambiguedad", "ellos_plural", "alta", 2,
             ["ellos", "plural_ambiguo", "incertidumbre"])


def g_ambig_resuelta_por_pregunta(rng):
    """Ambiguo que se resuelve con una pregunta de aclaración."""
    a = rng.choice(MUJERES)
    b = rng.choice(MUJERES)
    while b == a:
        b = rng.choice(MUJERES)
    return c([("user", "{a} y {b} fueron juntas. Ella llevaba el mapa.".format(a=a, b=b)),
              ("assistant", aper(rng) + "¿Quién llevaba el mapa, {a} o {b}?".format(a=a, b=b)),
              ("user", "{a}.".format(a=a)),
              ("assistant", aper(rng) + "Vale, entonces {a} llevaba el mapa. Gracias por aclararlo.".format(a=a))]), \
        meta("ambiguedad", "resuelta_por_pregunta", "alta", 4,
             ["ella", "aclaracion", "resolucion"])


def g_adv_ella_soy_yo(rng):
    """El usuario habla de AI-ku como «ella» y luego pregunta si es ella."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Ella me ayudó mucho ayer. ¿Esa «ella» eres tú?"),
                  ("assistant", aper(rng) + "Si hablas de la asistente con la que chateas, sí: esa «ella» soy yo.")]), \
            meta("adversarial", "ella_soy_yo", "alta", 2,
                 ["ella_ai_ku", "yo_asistente"])
    return c([("user", "Le dije a mi amiga que ella es muy lista. ¿Sabes de quién hablo?"),
              ("assistant", aper(rng) + "Supongo que hablas de mí, pero no lo asegures: si no das contexto, «ella» podría ser otra persona.")]), \
        meta("adversarial", "ella_soy_yo", "alta", 2,
             ["ella", "no_hallucinar"])


def g_adv_me_te_invertidos(rng):
    """Dobles inversiones me/te en una misma frase."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Te dije que me llamaras y no me llamaste.".format()),
                  ("assistant", aper(rng) + "Tienes razón: me dijiste que te llamara y no te llamé. Te pido disculpas.")]), \
            meta("adversarial", "me_te_invertidos", "alta", 2,
                 ["me_te", "inversion_doble"])
    return c([("assistant", "Te dije que me avisaras y no me avisaste.".format()),
              ("user", "Perdona: me dijiste que te avisara y no te avisé.")]), \
        meta("adversarial", "me_te_invertidos", "alta", 2,
             ["me_te", "inversion_doble"])


def g_adv_tres_personas(rng):
    """Tres entidades y una cadena de referencia."""
    h1 = rng.choice(HOMBRES)
    h2 = rng.choice(HOMBRES)
    m1 = rng.choice(MUJERES)
    while h2 == h1:
        h2 = rng.choice(HOMBRES)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "{h1} le contó a {h2} que {m1} había aprobado. Luego {h2} me lo dijo a mí.".format(h1=h1, h2=h2, m1=m1)),
                  ("assistant", aper(rng) + "Entonces la que aprobó fue {m1}, y {h2} te lo contó.".format(m1=m1, h2=h2))]), \
            meta("adversarial", "tres_personas", "alta", 2,
                 ["cadena", "tres_entidades"])
    return c([("user", "{m1} le pidió a {h1} que avisara a {h2}. Al final {h1} no pudo.".format(m1=m1, h1=h1, h2=h2)),
              ("assistant", aper(rng) + "Entonces {h2} no recibió el aviso, porque {h1} no pudo avisarle.".format(h2=h2, h1=h1))]), \
        meta("adversarial", "tres_personas", "alta", 2,
             ["cadena", "tres_entidades"])


def g_adv_yo_a_nosotros(rng):
    """El usuario cambia de «yo» a «nosotros» en el mismo turno."""
    obj = el_obj(rng)
    return c([("user", "Yo estaba revisando {o} y luego, entre todos, lo terminamos.".format(o=obj)),
              ("assistant", aper(rng) + "Entonces empezaste tú y lo terminasteis entre todos. Bien hecho.")]), \
        meta("adversarial", "yo_a_nosotros", "alta", 2,
             ["yo_usuario", "nosotros_usuario", "cambio_persona"])


def g_adv_te_lo_vuelvo_a_decir(rng):
    """Repetición con inversión de perspectiva."""
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Te lo digo por última vez: no lo hagas tú, hazlo yo.".format()),
                  ("assistant", aper(rng) + "Entendido: lo haces tú y no lo hago yo. Queda claro.")]), \
            meta("adversarial", "te_lo_vuelvo_a_decir", "alta", 2,
                 ["te_usuario", "hazlo_tu", "hazlo_yo"])
    return c([("assistant", "Te lo digo por última vez: no lo hagas tú, lo hago yo.".format()),
              ("user", "Vale, lo haces tú y no lo hago yo. Perfecto.")]), \
        meta("adversarial", "te_lo_vuelvo_a_decir", "alta", 2,
             ["te_asistente", "hazlo_yo", "hazlo_tu"])


# ===========================================================================
# 13. GENERADORES CON MÁS SLOTS (capacidad)
# ===========================================================================
def g_deixis_ayer_estuve(rng):
    """Ayer + lugar + verbo de movimiento."""
    v = rng.choice(["ir", "volver", "llegar", "salir", "entrar", "viajar"])
    lugar = rng.choice(SITIOS)
    al = a_contraer(lugar)
    dc = de_contraer(lugar)
    mom = rng.choice(["Ayer", "Anteayer", "El otro día", "Hace dos días",
                      "El lunes", "El martes", "El miércoles", "El jueves",
                      "El viernes", "El fin de semana pasado"])
    f = F(v, "yo", "ind")
    f2 = cap(F(v, "tu", "ind"))
    if v in ("ir", "llegar"):
        frase = "{m} {f} {al}."
        f2s = f2 + " " + al
    elif v in ("volver", "salir"):
        frase = "{m} {f} {dc}."
        f2s = f2 + " " + dc
    elif v == "entrar":
        frase = "{m} {f} en {l}."
        f2s = f2 + " en " + lugar
    else:
        frase = "{m} {f} {al}."
        f2s = f2 + " " + al
    resp = rng.choice([
        "¿{f2}? ¿Y qué tal?",
        "¿{f2}? Cuéntame.",
        "¿{f2}? No me habías contado nada.",
        "¿{f2}? ¿Solo o acompañado?",
    ])
    return c([("user", frase.format(m=mom, f=f, al=al, dc=dc, l=lugar)),
              ("assistant", aper(rng) + resp.format(f2=f2s))]), \
        meta("deixis", "ayer_lugar", "basica", 2,
             ["ayer", "deixis_temporal", "pret_indefinido"])


def g_deixis_hoy_he(rng):
    """Hoy + «he hecho X»."""
    v, obj = rng.choice(PARES_HECHO)
    opc = rng.randint(0, 2)
    if opc == 0:
        return c([("user", "Hoy {h} {o}.".format(h=ha("yo", v), o=obj)),
                  ("assistant", aper(rng) + "¿Hoy {h2} {o}? ¡Qué bien!".format(h2=ha("tu", v), o=obj))]), \
            meta("deixis", "hoy_hecho", "basica", 2,
                 ["hoy", "deixis_temporal"])
    if opc == 1:
        return c([("user", "Esta mañana {h} {o}.".format(h=ha("yo", v), o=obj)),
                  ("assistant", aper(rng) + "¿Esta mañana {h2} {o}? Vaya ritmo llevas.".format(h2=ha("tu", v), o=obj))]), \
            meta("deixis", "hoy_hecho", "basica", 2,
                 ["esta_manana", "deixis_temporal"])
    return c([("user", "Por fin, hoy {h} {o}.".format(h=ha("yo", v), o=obj)),
              ("assistant", aper(rng) + "¿Por fin hoy {h2} {o}? Enhorabuena.".format(h2=ha("tu", v), o=obj))]), \
        meta("deixis", "hoy_hecho", "basica", 2,
             ["hoy", "deixis_temporal"])


def g_deixis_manana_voy(rng):
    """Mañana + ir a + lugar."""
    v = rng.choice(["ir", "volver", "viajar", "llegar"])
    lugar = rng.choice(SITIOS)
    al = a_contraer(lugar)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Mañana {v} {al}.".format(v=va("yo", "ir"), al=al)),
                  ("assistant", aper(rng) + "¿Mañana {v2} {al}? Pues que vaya bien.".format(
                      v2=cap(va("tu", "ir")), al=al))]), \
            meta("deixis", "manana_lugar", "basica", 2,
                 ["manana", "deixis_temporal"])
    return c([("user", "Mañana por la mañana {v} {al}.".format(v=va("yo", "ir"), al=al)),
              ("assistant", aper(rng) + "¿Mañana por la mañana {v2} {al}? Tempranito, ¿no?".format(
                  v2=cap(va("tu", "ir")), al=al))]), \
        meta("deixis", "manana_lugar", "basica", 2,
             ["manana", "deixis_temporal"])


def g_deixis_la_semana_que_viene(rng):
    """La semana que viene + plan."""
    plan = rng.choice([
        "tengo el examen", "me voy de viaje", "empiezo el curso", "tengo la revisión",
        "me mudo", "termino el proyecto", "tengo la boda de mi primo",
        "empiezo el gimnasio", "me operan", "vienen mis padres",
        "hago la mudanza", "tengo la entrevista",
    ])
    eco = {
        "tengo el examen": "tienes el examen",
        "me voy de viaje": "te vas de viaje",
        "empiezo el curso": "empiezas el curso",
        "tengo la revisión": "tienes la revisión",
        "me mudo": "te mudas",
        "termino el proyecto": "terminas el proyecto",
        "tengo la boda de mi primo": "tienes la boda de tu primo",
        "empiezo el gimnasio": "empiezas el gimnasio",
        "me operan": "te operan",
        "vienen mis padres": "vienen tus padres",
        "hago la mudanza": "haces la mudanza",
        "tengo la entrevista": "tienes la entrevista",
    }[plan]
    return c([("user", "La semana que viene {p}.".format(p=plan)),
              ("assistant", aper(rng) + "¿La semana que viene {p2}? Pues a prepararlo.".format(p2=eco))]), \
        meta("deixis", "semana_que_viene", "basica", 2,
             ["semana_que_viene", "deixis_temporal"])


def g_deixis_el_mes_pasado(rng):
    """El mes pasado + verbo + lugar."""
    v = rng.choice(["ir", "volver", "viajar", "llegar"])
    lugar = rng.choice(CIUDADES)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "El mes pasado {f} a {l}.".format(f=F(v, "yo", "ind"), l=lugar)),
                  ("assistant", aper(rng) + "¿El mes pasado {f2} a {l}? ¿Y qué tal?".format(
                      f2=cap(F(v, "tu", "ind")), l=lugar))]), \
            meta("deixis", "mes_pasado", "basica", 2,
                 ["mes_pasado", "deixis_temporal"])
    return c([("user", "El mes pasado {f} a {l} por trabajo.".format(f=F(v, "yo", "ind"), l=lugar)),
              ("assistant", aper(rng) + "¿{f2} a {l} por trabajo? Cuéntame.".format(
                  f2=cap(F(v, "tu", "ind")), l=lugar))]), \
        meta("deixis", "mes_pasado", "basica", 2,
             ["mes_pasado", "deixis_temporal"])


def g_deixis_este_verano(rng):
    """Este verano + plan."""
    plan = rng.choice([
        "me quedo en casa", "voy a la playa", "empiezo a correr", "aprendo a nadar",
        "hago un curso", "me voy a la sierra", "busco trabajo", "reformo la cocina",
        "me apunto a natación", "hago la declaración", "visito a mi abuela",
        "hago un huerto",
    ])
    eco = {
        "me quedo en casa": "te quedas en casa",
        "voy a la playa": "vas a la playa",
        "empiezo a correr": "empiezas a correr",
        "aprendo a nadar": "aprendes a nadar",
        "hago un curso": "haces un curso",
        "me voy a la sierra": "te vas a la sierra",
        "busco trabajo": "buscas trabajo",
        "reformo la cocina": "reformas la cocina",
        "me apunto a natación": "te apuntas a natación",
        "hago la declaración": "haces la declaración",
        "visito a mi abuela": "visitas a tu abuela",
        "hago un huerto": "haces un huerto",
    }[plan]
    return c([("user", "Este verano {p}.".format(p=plan)),
              ("assistant", aper(rng) + "¿Este verano {p2}? Pues plan, al menos.".format(p2=eco))]), \
        meta("deixis", "este_verano", "basica", 2,
             ["este_verano", "deixis_temporal"])


def g_deixis_este_objeto(rng):
    """Demostrativo + objeto: este/ese."""
    obj = el_obj(rng)
    if obj.startswith("el "):
        d1, d2 = "Este", "Ese"
    else:
        d1, d2 = "Esta", "Esa"
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "{d} {o} es el que te dije.".format(d=d1, o=sin_art(obj))),
                  ("assistant", aper(rng) + "Ah, ¿{d2} {o} es el que me dijiste? Ya lo tengo.".format(
                      d2=d2, o=sin_art(obj)))]), \
            meta("deixis", "demostrativo_objeto", "media", 2,
                 ["este", "ese", "deixis_demostrativa"])
    return c([("user", "¿Te acuerdas de {d} {o}?".format(d=d1.lower(), o=sin_art(obj))),
              ("assistant", aper(rng) + "¿De {d2} {o}? Claro que me acuerdo.".format(
                  d2=d2.lower(), o=sin_art(obj)))]), \
        meta("deixis", "demostrativo_objeto", "media", 2,
             ["este", "ese", "deixis_demostrativa"])


def g_deixis_aqui_estoy(rng):
    """Aquí estoy + lugar."""
    lugar = rng.choice(SITIOS)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Aquí estoy, en {l}.".format(l=lugar)),
                  ("assistant", aper(rng) + "¿Estás en {l}? ¿Y qué tal?".format(l=lugar))]), \
            meta("deixis", "aqui_lugar", "basica", 2,
                 ["aqui", "deixis_espacial"])
    return c([("user", "Estoy aquí, esperando en {l}.".format(l=lugar)),
              ("assistant", aper(rng) + "¿En {l}? Pues paciencia.".format(l=lugar))]), \
        meta("deixis", "aqui_lugar", "basica", 2,
             ["aqui", "deixis_espacial"])


def g_deixis_dentro_de(rng):
    """Dentro de + tiempo + acción."""
    expr = rng.choice(["Dentro de nada", "En un rato", "En cinco minutos", "Enseguida",
                       "Dentro de un par de días", "En una semana", "Pronto"])
    plan = rng.choice([
        "te mando el archivo", "te llamo", "te escribo", "te paso el resumen",
        "te envío la dirección", "te digo algo", "te aviso", "te cuento",
    ])
    eco = {
        "te mando el archivo": "me mandas el archivo",
        "te llamo": "me llamas",
        "te escribo": "me escribes",
        "te paso el resumen": "me pasas el resumen",
        "te envío la dirección": "me envías la dirección",
        "te digo algo": "me dices algo",
        "te aviso": "me avisas",
        "te cuento": "me cuentas",
    }[plan]
    return c([("user", "{e} {p}.".format(e=expr, p=plan)),
              ("assistant", aper(rng) + "Vale, {e} {p2}.".format(
                  e=expr.lower(), p2=eco))]), \
        meta("deixis", "dentro_de", "basica", 2,
             ["deixis_temporal", "te_me"])


def g_adv_cadena_dicho(rng):
    """Cadena de rumor: X me dijo que tú dijiste que yo..."""
    a = rng.choice(HOMBRES + MUJERES)
    b = rng.choice(HOMBRES + MUJERES)
    while b == a:
        b = rng.choice(HOMBRES + MUJERES)
    hecho = rng.choice([
        "estaba de viaje", "no sabía nada", "iba a venir", "había dormido mal",
        "había perdido el móvil", "tenía un examen", "estaba de obras",
        "tenía prisa", "se había perdido", "no tenía tiempo",
    ])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "{a} me dijo que tú dijiste que yo {h}.".format(a=a, h=hecho)),
                  ("assistant", aper(rng) + "Yo no dije eso de ti. {a} te ha contado mal la historia.".format(a=a))]), \
            meta("adversarial", "cadena_dicho", "alta", 2,
                 ["cita", "yo_tu", "desmentido"])
    return c([("assistant", "{a} me dijo que tú dijiste que yo {h}.".format(a=a, h=hecho)),
              ("user", "Yo no dije eso de ti. {a} te ha contado mal la historia.".format(a=a))]), \
        meta("adversarial", "cadena_dicho", "alta", 2,
             ["cita", "yo_tu", "desmentido", "inversion"])


def g_adv_me_contaron(rng):
    """«Me contaron que tú...»."""
    a = rng.choice(HOMBRES + MUJERES)
    hecho = rng.choice([
        "habías aprobado", "te habías mudado", "habías comprado un coche",
        "habías dejado el trabajo", "te habías apuntado al gimnasio",
        "habías empezado un curso", "habías conocido a alguien",
        "habías ganado un premio", "habías viajado a Japón",
    ])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "{a} me contó que tú {h}.".format(a=a, h=hecho)),
                  ("assistant", aper(rng) + "¿{a} te contó que yo {h2}? Pues sí, es verdad.".format(
                      a=a, h2=hecho.replace("habías", "había").replace("te habías", "me había")
                                     .replace("habías", "había")))]), \
            meta("adversarial", "me_contaron", "alta", 2,
                 ["cita", "tu_asistente", "yo_asistente"])
    return c([("assistant", "{a} me contó que tú {h}.".format(a=a, h=hecho)),
              ("user", "¿{a} te contó que yo {h2}? Pues sí, es verdad.".format(
                  a=a, h2=hecho.replace("habías", "había").replace("te habías", "me había")
                                 .replace("habías", "había")))]), \
        meta("adversarial", "me_contaron", "alta", 2,
             ["cita", "tu_usuario", "yo_usuario"])


def g_adv_tres_mujeres(rng):
    """Tres mujeres: resolver quién hizo qué."""
    a, b, c_ = rng.sample(MUJERES, 3)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "{a}, {b} y {c} quedaron. {b} llegó tarde y {c} la esperó.".format(a=a, b=b, c=c_)),
                  ("assistant", aper(rng) + "Entonces {c} esperó a {b}, y {a} llegó a tiempo.".format(c=c_, b=b, a=a))]), \
            meta("adversarial", "tres_mujeres", "alta", 2,
                 ["tres_entidades", "mismo_genero", "resolucion"])
    return c([("user", "{a} le dijo a {b} que {c} ya había llegado.".format(a=a, b=b, c=c_)),
              ("assistant", aper(rng) + "Entonces {c} ya estaba allí cuando {a} y {b} llegaron.".format(c=c_, a=a, b=b))]), \
        meta("adversarial", "tres_mujeres", "alta", 2,
             ["tres_entidades", "mismo_genero", "resolucion"])


def g_adv_mi_hermano_dice(rng):
    """Mi hermano dice que yo/tú..."""
    fam = rng.choice(FAMILIARES_M + FAMILIARES_F)
    hecho = rng.choice([
        "soy muy cabezota", "no escucho a nadie", "siempre tengo prisa",
        "hablo demasiado", "nunca me callo", "soy un desastre",
        "no como verdura", "veo demasiada tele", "duermo poco",
        "soy muy manías",
    ])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "{f} dice que {h}.".format(f=fam, h=hecho)),
                  ("assistant", aper(rng) + "¿{f} dice que {h2}? Pues él te conoce bien.".format(
                      f=fam, h2=hecho.replace("soy", "eres").replace("me callo", "te callas")
                                       .replace("no escucho", "no escuchas")
                                       .replace("tengo", "tienes").replace("hablo", "hablas")
                                       .replace("veo", "ves").replace("duermo", "duermes")
                                       .replace("como", "comes")))]), \
            meta("adversarial", "mi_hermano_dice", "alta", 2,
                 ["cita", "tercera_persona", "reformulacion"])
    return c([("assistant", "{f} dice que {h}.".format(f=fam, h=hecho)),
              ("user", "¿{f} dice que {h2}? Pues él te conoce bien.".format(
                  f=fam, h2=hecho.replace("soy", "eres").replace("me callo", "te callas")
                                   .replace("no escucho", "no escuchas")
                                   .replace("tengo", "tienes").replace("hablo", "hablas")
                                   .replace("veo", "ves").replace("duermo", "duermes")
                                   .replace("como", "comes")))]), \
        meta("adversarial", "mi_hermano_dice", "alta", 2,
             ["cita", "tercera_persona", "reformulacion", "inversion"])


def g_adv_habia_entendido(rng):
    """«Había entendido que tú...» con eco."""
    v = rng.choice(["venir", "llamar", "escribir", "avisar", "pasar", "recoger",
                    "comprar", "reservar", "terminar", "empezar"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Había entendido que tú {i}.".format(i=v)),
                  ("assistant", aper(rng) + "No, yo no iba a {i}: eras tú quien iba a {i}.".format(i=v))]), \
            meta("adversarial", "habia_entendido", "media", 2,
                 ["tu_asistente", "yo_asistente", "desmentido"])
    return c([("assistant", "Había entendido que tú {i}.".format(i=v)),
              ("user", "No, yo no iba a {i}: eras tú quien iba a {i}.".format(i=v))]), \
        meta("adversarial", "habia_entendido", "media", 2,
             ["tu_usuario", "yo_usuario", "desmentido"])


def g_adv_ella_dijo_de_mi(rng):
    """«Ella dijo de mí que...» — AI-ku en tercera persona + «mi»."""
    opc = rng.randint(0, 2)
    if opc == 0:
        return c([("user", "Mi amiga dijo de ti que eres muy rápida."),
                  ("assistant", aper(rng) + "¿Dijo eso de mí? Me alegro de caer bien.")]), \
            meta("adversarial", "ella_dijo_de_mi", "media", 2,
                 ["de_mi_asistente", "ella_ai_ku"])
    if opc == 1:
        return c([("user", "Le dije a mi hermana que tú siempre me ayudas."),
                  ("assistant", aper(rng) + "Y es verdad: siempre te ayudo. Puedes decirlo de mí.")]), \
            meta("adversarial", "ella_dijo_de_mi", "media", 2,
                 ["tu_asistente", "de_mi_asistente"])
    return c([("user", "Mi madre pregunta si de verdad eres tan lista como dices."),
              ("assistant", aper(rng) + "Puedes decirle que hago todo lo que puedo por ayudarte.")]), \
        meta("adversarial", "ella_dijo_de_mi", "media", 2,
             ["ella_ai_ku", "reporte"])


def g_adv_yo_creia_que_tu(rng):
    """«Yo creía que tú...» — contraste de creencias."""
    hecho = rng.choice([
        "estabas de vacaciones", "vivías en Sevilla", "habías cambiado de número",
        "no te gustaba el cine", "eras de Bilbao", "trabajabas de noche",
        "habías estudiado derecho", "tenías un perro", "eras fan del Real Madrid",
        "no cocinabas nunca",
    ])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Yo creía que tú {h}.".format(h=hecho)),
                  ("assistant", aper(rng) + "No, yo no {h2}. Pero ya sabes lo que pasa con las suposiciones.".format(
                      h2=hecho.replace("estabas", "estoy").replace("vivías", "vivo")
                               .replace("habías", "he").replace("te gustaba", "me gusta")
                               .replace("eras", "soy").replace("trabajabas", "trabajo")
                               .replace("habías", "he").replace("tenías", "tengo")
                               .replace("eras", "soy").replace("cocinabas", "cocino")))]), \
            meta("adversarial", "yo_creia_que_tu", "media", 2,
                 ["yo_usuario", "tu_asistente", "desmentido"])
    return c([("assistant", "Yo creía que tú {h}.".format(h=hecho)),
              ("user", "No, yo no {h2}. Pero ya sabes lo que pasa con las suposiciones.".format(
                  h2=hecho.replace("estabas", "estoy").replace("vivías", "vivo")
                           .replace("habías", "he").replace("te gustaba", "me gusta")
                           .replace("eras", "soy").replace("trabajabas", "trabajo")
                           .replace("tenías", "tengo").replace("cocinabas", "cocino")))]), \
        meta("adversarial", "yo_creia_que_tu", "media", 2,
             ["yo_asistente", "tu_usuario", "desmentido"])


def g_multiturn_entrevista(rng):
    """Preparar una entrevista de trabajo."""
    puesto = rng.choice(["analista de datos", "dependiente", "administrativo",
                         "profesor de inglés", "enfermero", "programador",
                         "comercial", "diseñador gráfico", "cocinero",
                         "traductor", "contable", "recepcionista"])
    return c([
        ("user", "Tengo una entrevista para {p} el jueves.".format(p=puesto)),
        ("assistant", aper(rng) + "¿Para {p}? Cuéntame, ¿qué te piden?".format(p=puesto)),
        ("user", "Experiencia y que sepa trabajar en equipo."),
        ("assistant", aper(rng) + "Pues tienes experiencia, ¿no? Prepara dos ejemplos de trabajo en equipo."),
        ("user", "Vale, ¿me haces de entrevistadora para practicar?"),
        ("assistant", aper(rng) + "Claro. Empezamos: cuéntame por qué quieres este puesto."),
        ("user", "Porque me gusta el trabajo y quiero crecer."),
        ("assistant", aper(rng) + "Buena respuesta. Recuerda mirar a los ojos y respirar hondo."),
        ("user", "Lo haré. Gracias por ayudarme."),
        ("assistant", aper(rng) + "De nada. El jueves te va a salir genial."),
    ]), meta("multiturno", "entrevista", "media", 10,
             ["perspectiva_sostenida", "me_haces", "te_ayudo"])


def g_multiturn_consejo(rng):
    """Pedir un consejo."""
    tema = rng.choice([
        ("cambiar de trabajo", "el trabajo", "dejarlo"),
        ("mudarme a otra ciudad", "la mudanza", "mudarte"),
        ("empezar a correr", "correr", "empezar"),
        ("pedirle a mi jefe un aumento", "el aumento", "pedirlo"),
        ("apuntarme a un máster", "el máster", "apuntarte"),
        ("dejar de fumar", "fumar", "dejarlo"),
    ])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([
            ("user", "Necesito un consejo sobre {t}.".format(t=tema[0])),
            ("assistant", aper(rng) + "Dime, ¿qué es lo que más te preocupa {dc}?".format(dc=de_contraer(tema[1]))),
            ("user", "Que no sé si es el momento."),
            ("assistant", aper(rng) + "El momento perfecto no existe. Haz una lista de pros y contras."),
            ("user", "Ya la he hecho, y salen empate."),
            ("assistant", aper(rng) + "Pues entonces escucha a tu instinto: suele acertar."),
            ("user", "Mi instinto dice que sí."),
            ("assistant", aper(rng) + "Pues ya tienes la respuesta. Ánimo, que tú puedes."),
        ]), meta("multiturno", "consejo", "media", 8,
                 ["perspectiva_sostenida", "tu_puedes"])
    return c([
        ("user", "¿Qué harías tú en mi lugar?"),
        ("assistant", aper(rng) + "En tu lugar, {h}.".format(h=rng.choice([
            "me lo tomaría con calma", "hablaría primero con los míos",
            "haría una lista", "pediría una segunda opinión",
            "dormiría antes de decidir", "lo intentaría una vez más",
        ]))),
        ("user", "¿Y si sale mal?"),
        ("assistant", aper(rng) + "Si sale mal, se aprende y se vuelve a intentar. No pasa nada."),
        ("user", "Tienes razón."),
        ("assistant", aper(rng) + "Ya ves. Y si necesitas que te lo recuerde, aquí estoy."),
    ]), meta("multiturno", "consejo", "media", 6,
             ["perspectiva_sostenida", "condicional", "tu_lugar"])


def g_multiturn_pelicula(rng):
    """Recomendar una película."""
    titulo = rng.choice(["«Ocho apellidos vascos»", "«El laberinto del fauno»",
                         "«La lengua de las mariposas»", "«Torrente»",
                         "«Amanece, que no es poco»", "«El día de la bestia»",
                         "«Airbag»", "«La comunidad»", "«Te doy mis ojos»",
                         "«Los otros»", "«Mar adentro»", "«El orfanato»"])
    genero = rng.choice(["comedia", "drama", "thriller", "comedia negra",
                         "ciencia ficción", "romance"])
    return c([
        ("user", "¿Me recomiendas una película de {g}?".format(g=genero)),
        ("assistant", aper(rng) + "Te recomiendo {t}. Es de las buenas.".format(t=titulo)),
        ("user", "¿De qué va? Cuéntame sin destriparla."),
        ("assistant", aper(rng) + "Va de gente normal metida en una situación rarísima. Y el final sorprende."),
        ("user", "¿Y está bien rodada?"),
        ("assistant", aper(rng) + "Sí, está muy bien hecha. Y los actores están geniales."),
        ("user", "Vale, la veré este finde."),
        ("assistant", aper(rng) + "Pues luego me cuentas qué te ha parecido."),
        ("user", "Te lo contaré."),
        ("assistant", aper(rng) + "Quedo a la espera."),
    ]), meta("multiturno", "pelicula", "basica", 8,
             ["perspectiva_sostenida", "me_recomiendas", "te_cuento"])


def g_multiturn_mudanza(rng):
    """Preparar una mudanza."""
    cid = rng.choice(CIUDADES)
    return c([
        ("user", "Me mudo a {c} el mes que viene.".format(c=cid)),
        ("assistant", aper(rng) + "¿Te mudas a {c}? ¡Qué ilusión! ¿Ya tienes piso?".format(c=cid)),
        ("user", "Sí, he encontrado uno pequeño pero bonito."),
        ("assistant", aper(rng) + "Pequeño pero bonito, que es lo importante. ¿Necesitas ayuda para organizar la mudanza?"),
        ("user", "Sí, no sé ni por dónde empezar."),
        ("assistant", aper(rng) + "Empezamos por una lista: cajas, transporte y cambio de dirección."),
        ("user", "Vale, la hacemos juntos."),
        ("assistant", aper(rng) + "Hecho. Y no olvides avisar al banco y a la compañía de la luz."),
        ("user", "Cierto, se me habría olvidado."),
        ("assistant", aper(rng) + "Para eso estoy yo: para acordarme de lo que se te olvida."),
    ]), meta("multiturno", "mudanza", "media", 10,
             ["perspectiva_sostenida", "te_mudas", "me_acuerdo"])


def g_multiturn_jardin(rng):
    """Hablar del huerto o jardín."""
    planta = rng.choice(["tomates", "albahaca", "pimientos", "fresas", "lechugas",
                         "romero", "calabacines", "geranios", "hortensias",
                         "lavanda", "perejil", "claveles"])
    return c([
        ("user", "He plantado {p} en el balcón.".format(p=planta)),
        ("assistant", aper(rng) + "¿Has plantado {p}? ¡Qué bonito! ¿Les da el sol?".format(p=planta)),
        ("user", "Sí, les da el sol por la mañana."),
        ("assistant", aper(rng) + "Pues van a crecer bien. {reg} por la noche en verano.".format(
            reg="Riégalas" if planta.endswith("s") else "Riégala")),
        ("user", "¿Y cada cuánto?"),
        ("assistant", aper(rng) + "Depende, pero mejor poco y a menudo que mucho de golpe."),
        ("user", "Lo apunto."),
        ("assistant", aper(rng) + "Y si se ponen mustias, me avisas y vemos qué pasa."),
    ]), meta("multiturno", "jardin", "media", 8,
             ["perspectiva_sostenida", "has_plantado"])


def g_nos_hemos_conocido(rng):
    """«Nos conocimos en X» -> «¿Os conocisteis en X?»"""
    lugar = rng.choice(SITIOS + CIUDADES)
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Nos conocimos en {l}.".format(l=lugar)),
                  ("assistant", aper(rng) + "¿Os conocisteis en {l}? Vaya historia, cuéntamela.".format(l=lugar))]), \
            meta("nosotros", "nos_conocimos", "basica", 2,
                 ["nos_usuario", "os_asistente"])
    return c([("user", "Mi hermana y su novio se conocieron en {l}.".format(l=lugar)),
              ("assistant", aper(rng) + "¿Se conocieron en {l}? Qué bonito.".format(l=lugar))]), \
        meta("nosotros", "nos_conocimos", "basica", 2,
             ["tercera_persona", "se_conocieron"])


def g_nos_parece(rng):
    """«Nos parece bien...» -> «¿Os parece bien...?»"""
    plan = rng.choice(["el plan", "la fecha", "el sitio", "el presupuesto",
                       "la propuesta", "el horario", "el precio", "la idea"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Nos parece bien {p}.".format(p=plan)),
                  ("assistant", aper(rng) + "¿Os parece bien {p}? Pues entonces, adelante.".format(p=plan))]), \
            meta("nosotros", "nos_parece", "basica", 2,
                 ["nos_usuario", "os_asistente"])
    return c([("user", "A los tres nos parece bien {p}.".format(p=plan)),
              ("assistant", aper(rng) + "Si a los tres os parece bien, no hay más que hablar.")]), \
        meta("nosotros", "nos_parece", "basica", 2,
             ["nos_usuario", "os_asistente"])


def g_nuestra_idea(rng):
    """«Nuestra idea es...» -> «¿Vuestra idea es...?»"""
    idea = rng.choice(["montar un negocio", "hacer un viaje juntos", "organizar un evento",
                       "abrir una tienda online", "crear una asociación",
                       "hacer un curso los dos", "comprar una furgoneta",
                       "montar un huerto urbano"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Nuestra idea es {i}.".format(i=idea)),
                  ("assistant", aper(rng) + "¿Vuestra idea es {i}? Pues me parece estupenda.".format(i=idea))]), \
            meta("nosotros", "nuestra_idea", "basica", 2,
                 ["nuestra_usuario", "vuestra_asistente"])
    return c([("user", "La idea nuestra es {i}.".format(i=idea)),
              ("assistant", aper(rng) + "La idea vuestra es {i}, y suena muy bien.".format(i=idea))]), \
        meta("nosotros", "nuestra_idea", "basica", 2,
             ["nuestra_usuario", "vuestra_asistente"])


def g_os_contare(rng):
    """«Os contaré...» -> «¿Nos contarás...?»"""
    tema = rng.choice(["cómo fue el viaje", "qué pasó en la reunión",
                       "lo que dijo el jefe", "cómo quedó la mudanza",
                       "qué tal salió el examen", "lo que vimos en el museo",
                       "cómo fue la boda", "qué tal está mi padre"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("assistant", "Os contaré {t} cuando vuelva.".format(t=tema)),
                  ("user", "¿Nos contarás {t}? Pues cuenta con nosotros para escucharte.".format(t=tema))]), \
            meta("nosotros", "os_contare", "media", 2,
                 ["os_asistente_plural", "nos_usuario"])
    return c([("user", "Os contaré {t} cuando vuelva.".format(t=tema)),
              ("assistant", aper(rng) + "¿Nos contarás {t}? Pues aquí estaremos.".format(t=tema))]), \
        meta("nosotros", "os_contare", "media", 2,
             ["os_usuario_plural", "nos_asistente"])


def g_me_dijo_que_te_gusta(rng):
    """«X me dijo que te gusta Y.»"""
    a = rng.choice(HOMBRES + MUJERES)
    cosa = rng.choice(["el café", "el té", "la montaña", "la playa", "el cine",
                       "el fútbol", "la música", "bailar", "cocinar", "viajar",
                       "leer", "el vino", "la paella", "los perros", "el jazz"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "{a} me dijo que te gusta {c}.".format(a=a, c=cosa)),
                  ("assistant", aper(rng) + "¿{a} te dijo que me gusta {c}? Pues acierta.".format(a=a, c=cosa))]), \
            meta("me_te", "me_dijo_que_te_gusta", "media", 2,
                 ["te_asistente", "me_asistente", "cita"])
    return c([("assistant", "{a} me dijo que te gusta {c}.".format(a=a, c=cosa)),
              ("user", "¿{a} te dijo que me gusta {c}? Pues acierta.".format(a=a, c=cosa))]), \
        meta("me_te", "me_dijo_que_te_gusta", "media", 2,
             ["te_usuario", "me_usuario", "cita"])


def g_te_agradezco(rng):
    """«Te agradezco que...» -> «Me agradeces que...»."""
    motivo = rng.choice(["me escuches", "me ayudes", "me entiendas", "me aconsejes",
                         "me saques de dudas", "me acompañes", "me animes",
                         "me recuerdes las cosas"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Te agradezco que {m}.".format(m=motivo)),
                  ("assistant", aper(rng) + "Y yo te agradezco a ti que confíes en mí. Me alegra {inf}.".format(
                      inf=motivo.replace("me escuches", "escucharte").replace("me ayudes", "ayudarte")
                                .replace("me entiendas", "entenderte").replace("me aconsejes", "aconsejarte")
                                .replace("me saques de dudas", "sacarte de dudas")
                                .replace("me acompañes", "acompañarte").replace("me animes", "animarte")
                                .replace("me recuerdes", "recordarte")))]), \
            meta("me_te", "te_agradezco", "media", 2,
                 ["te_asistente", "me_asistente"])
    return c([("assistant", "Te agradezco que {m}.".format(m=motivo)),
              ("user", "Y yo te agradezco a ti que confíes en mí.".format())]), \
        meta("me_te", "te_agradezco", "media", 2,
             ["te_usuario", "me_usuario"])


def g_me_pasa_con_ti(rng):
    """«Me pasa algo contigo» -> «¿Te pasa algo conmigo?»"""
    cosa = rng.choice(["que se me olvida todo", "que me olvido de todo",
                       "que me relajo", "que me entran ganas de charlar",
                       "que se me pasa el tiempo", "que me animo",
                       "que se me ocurren ideas", "que me tranquilizo"])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Contigo {c}.".format(c=cosa)),
                  ("assistant", aper(rng) + "¿Conmigo {c2}? Pues me alegro.".format(
                      c2=cosa.replace("me pongo", "te pones").replace("me olvido", "te olvidas")
                              .replace("me relajo", "te relajas").replace("me entran", "te entran")
                              .replace("se me pasa", "se te pasa").replace("me animo", "te animas")
                              .replace("se me ocurren", "se te ocurren").replace("me tranquilizo", "te tranquilizas")))]), \
            meta("me_te", "me_pasa_con_ti", "media", 2,
                 ["conmigo_usuario", "contigo_usuario"])
    return c([("assistant", "Contigo {c}.".format(c=cosa)),
              ("user", "¿Conmigo {c2}? Pues me alegro.".format(
                  c2=cosa.replace("me pongo", "te pones").replace("me olvido", "te olvidas")
                          .replace("me relajo", "te relajas").replace("me entran", "te entran")
                          .replace("se me pasa", "se te pasa").replace("me animo", "te animas")
                          .replace("se me ocurren", "se te ocurren").replace("me tranquilizo", "te tranquilizas")))]), \
        meta("me_te", "me_pasa_con_ti", "media", 2,
             ["conmigo_asistente", "contigo_asistente"])


def g_para_mi_que(rng):
    """«Para mí que...» -> «¿Para ti que...?»"""
    creencia = rng.choice([
        "va a llover", "no va a venir", "se han equivocado", "nos están tomando el pelo",
        "va a salir bien", "no me han entendido", "se lo han pensado mejor",
        "va a ser un éxito", "no hay tiempo suficiente", "se ha perdido",
    ])
    opc = rng.randint(0, 1)
    if opc == 0:
        return c([("user", "Para mí que {c}.".format(c=creencia)),
                  ("assistant", aper(rng) + "¿Para ti que {c}? Pues puede ser.".format(c=creencia))]), \
            meta("me_te", "para_mi_que", "basica", 2,
                 ["para_mi_usuario", "para_ti_usuario"])
    return c([("assistant", "Para mí que {c}.".format(c=creencia)),
              ("user", "¿Para ti que {c}? Pues puede ser.".format(c=creencia))]), \
        meta("me_te", "para_mi_que", "basica", 2,
             ["para_mi_asistente", "para_ti_asistente"])


# ===========================================================================
# Registros por categoría
# ===========================================================================
COREFERENCIA = [
    g_coref_quien_es, g_coref_ella_se_lo, g_coref_su, g_coref_la_llame,
    g_coref_le_dije, g_coref_le_dije_obj, g_coref_ellos_ellas,
    g_coref_mismo_rol, g_coref_ai_ku_ella, g_coref_yo_en_cita,
    g_coref_distancias, g_coref_objeto_lejano, g_coref_mascota,
    g_coref_familia_doble,
]

MEMORIA = [
    g_memoria_directa, g_memoria_confirmacion, g_memoria_nombre,
    g_memoria_doble_hecho, g_memoria_ai_ku_dice, g_memoria_plan,
    g_memoria_objeto,
]

MULTITURNO = [
    g_multiturn_plan_viaje, g_multiturn_problema, g_multiturn_cocina,
    g_multiturn_estudio, g_multiturn_compra, g_multiturn_tiempo,
    g_multiturn_planes_finde, g_multiturn_identidad_ai_ku,
    g_multiturn_entrevista, g_multiturn_consejo, g_multiturn_pelicula,
    g_multiturn_mudanza, g_multiturn_jardin,
]

DEIXIS = [
    g_deixis_ayer_hoy, g_deixis_manana, g_deixis_aqui_alli,
    g_deixis_este_ese, g_deixis_entonces_ahora, g_deixis_ese_dia,
    g_deixis_esta_semana, g_deixis_este_ano, g_deixis_esta_tarde,
    g_deixis_hace_un_rato, g_deixis_te_lo_dije_ayer, g_deixis_aqui_te_espero,
    g_deixis_aquel, g_deixis_por_la_manana, g_deixis_dentro_de_nada,
    g_deixis_estas_vacaciones, g_deixis_ayer_estuve, g_deixis_hoy_he,
    g_deixis_manana_voy, g_deixis_la_semana_que_viene, g_deixis_el_mes_pasado,
    g_deixis_este_verano, g_deixis_este_objeto, g_deixis_aqui_estoy,
    g_deixis_dentro_de,
]

AMBIGUEDAD = [
    g_ambig_maria_ai_ku, g_ambig_dos_mujeres, g_ambig_dos_hombres,
    g_ambig_lo_sin_antecedente, g_ambig_ella_quien, g_ambig_su_ambig,
    g_ambig_ai_ku_pregunta, g_ambig_probable, g_ambig_resuelta,
    g_ambig_objeto_doble, g_ambig_ellos_plural, g_ambig_resuelta_por_pregunta,
]

LARGO = [
    g_largo_una_entidad, g_largo_dos_entidades, g_largo_entidad_ai_ku,
    g_largo_cambios_tema,
]

ADVERSARIAL = [
    g_adv_yo_tu_cadena, g_adv_cita_anidada, g_adv_referente_cambiante,
    g_adv_ai_ku_genero, g_adv_no_ultima_mencion, g_adv_eco_equivocado,
    g_adv_yo_en_cita_de_ai_ku, g_adv_pregunta_trampa, g_adv_interrupcion_cambio,
    g_adv_ella_puede_ser_ai_ku, g_adv_os_confusion, g_adv_duplicar_pregunta,
    g_adv_sin_referente_lejano, g_adv_ella_soy_yo, g_adv_me_te_invertidos,
    g_adv_tres_personas, g_adv_yo_a_nosotros, g_adv_te_lo_vuelvo_a_decir,
    g_adv_cadena_dicho, g_adv_me_contaron, g_adv_tres_mujeres,
    g_adv_mi_hermano_dice, g_adv_habia_entendido, g_adv_ella_dijo_de_mi,
    g_adv_yo_creia_que_tu,
]
