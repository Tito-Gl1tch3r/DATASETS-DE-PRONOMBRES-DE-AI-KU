# -*- coding: utf-8 -*-
"""
scpd_generar.py — Generador del SCPD (Spanish Conversational Perspective Dataset).

Genera 250.000 ejemplos únicos de entrenamiento SFT en castellano (es-ES),
repartidos en 9 ficheros JSONL, con validación de calidad y deduplicación.

Uso:  python3 tools/scpd_generar.py [--seed N] [--archivo nombre.jsonl]
"""

import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from scpd_plantillas_a import (BASICA, IMPLICITOS, ME_TE, NOSOTROS,
                               AIKU_CIERRES, VOCATIVOS_AIKU)
from scpd_plantillas_b import (COREFERENCIA, MEMORIA, MULTITURNO, DEIXIS,
                               AMBIGUEDAD, LARGO, ADVERSARIAL,
                               g_sabes_a_quien_he_visto, g_quien_lo_ha_hecho,
                               g_yo_tambien, g_a_mi_tambien, g_te_necesito,
                               g_no_te_preocupes, g_me_preocupo_por_ti,
                               g_me_ha_dicho_que_te, g_nos_encanta,
                               g_hemos_decidido, g_os_ha_gustado,
                               g_nos_hemos_conocido, g_nos_parece,
                               g_nuestra_idea, g_os_contare,
                               g_me_dijo_que_te_gusta, g_te_agradezco,
                               g_me_pasa_con_ti, g_para_mi_que)

BASICA = list(BASICA) + [g_sabes_a_quien_he_visto, g_quien_lo_ha_hecho,
                         g_yo_tambien, g_a_mi_tambien]
ME_TE = list(ME_TE) + [g_te_necesito, g_no_te_preocupes, g_me_preocupo_por_ti,
                       g_me_ha_dicho_que_te, g_me_dijo_que_te_gusta,
                       g_te_agradezco, g_me_pasa_con_ti, g_para_mi_que]
NOSOTROS = list(NOSOTROS) + [g_nos_encanta, g_hemos_decidido, g_os_ha_gustado,
                             g_nos_hemos_conocido, g_nos_parece,
                             g_nuestra_idea, g_os_contare]

import random

# ---------------------------------------------------------------------------
# Objetivos por fichero: (número de ejemplos, [(grupo, peso), ...])
# ---------------------------------------------------------------------------
FICHEROS = {
    "perspective_basic.jsonl": (55000, [("basica", BASICA, 0.5),
                                        ("implicitos", IMPLICITOS, 0.5)]),
    "perspective_pronouns.jsonl": (67500, [("me_te", ME_TE, 0.63),
                                           ("nosotros", NOSOTROS, 0.37)]),
    "perspective_coreference.jsonl": (27500, [("correferencia", COREFERENCIA, 1.0)]),
    "perspective_memory.jsonl": (17500, [("memoria", MEMORIA, 1.0)]),
    "perspective_multiturn.jsonl": (27500, [("multiturno", MULTITURNO, 1.0)]),
    "perspective_deixis.jsonl": (12500, [("deixis", DEIXIS, 1.0)]),
    "perspective_ambiguity.jsonl": (12500, [("ambiguedad", AMBIGUEDAD, 1.0)]),
    "perspective_long_context.jsonl": (17500, [("largo", LARGO, 1.0)]),
    "perspective_adversarial.jsonl": (12500, [("adversarial", ADVERSARIAL, 1.0)]),
}
TOTAL = sum(v[0] for v in FICHEROS.values())

OUTDIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      "SCPD", "datasets")

# ---------------------------------------------------------------------------
# Validación de calidad
# ---------------------------------------------------------------------------
PALABRAS_INGLES = set("""
the and you your is are was were of to for with from this that hello hi thanks
please what who where when why how do does did have has had will would can could
should but or as at by be she it we they them our my so up down go get make like
know think say see want good bad big small time day year work home house friend
family name book city place thing people person man woman water food money car
school office shop store hospital doctor teacher student job life world way back
right left long short new old young well very really also just only more most
some any every all both other another same different first last next then now
today tomorrow yesterday always never often sometimes here there before after
during since until while because if although though than else even far near away
around about between among through without within along across behind beside
beyond onto upon under over into per via yes no wait really sure maybe
""".split())
# "no" y "has" son formas castellanas (haber); se quitan del filtro para
# evitar falsos positivos. "yes" no es castellano y se mantiene.
PALABRAS_INGLES -= {"no", "has"}

PALABRAS_LATAM = set("ustedes vos pibe piba che chido chamba laburo laburar "
                     "tuteás bacán carnal compa manito".split())

RE_PAL = re.compile(r"[a-záéíóúüñ]+")


def validar_texto(texto):
    """Devuelve None si el texto pasa los controles, o un mensaje de error."""
    if "{" in texto or "}" in texto:
        return "placeholder_sin_sustituir"
    if "  " in texto:
        return "doble_espacio"
    if texto != texto.rstrip():
        return "espacio_final"
    if texto.count("«") != texto.count("»"):
        return "comillas_desbalanceadas"
    if not texto[-1] in ".!?»":
        return "fin_sin_puntuacion"
    palabras = set(RE_PAL.findall(texto.lower()))
    eng = palabras & PALABRAS_INGLES
    if eng:
        return "ingles:" + ",".join(sorted(eng))
    la = palabras & PALABRAS_LATAM
    if la:
        return "latam:" + ",".join(sorted(la))
    return None


def validar_conversacion(convo):
    """Valida toda la conversación. Devuelve None o mensaje de error."""
    for turno in convo:
        if not turno["content"] or not turno["content"].strip():
            return "turno_vacio"
        if turno["role"] not in ("user", "assistant"):
            return "rol_invalido"
        err = validar_texto(turno["content"])
        if err:
            return err
    return None


# ---------------------------------------------------------------------------
# Decorador de variedad: añade coletillas y vocativos sin romper la perspectiva
# ---------------------------------------------------------------------------
COLETILLAS_INICIO_USUARIO = [
    "Oye, ", "Mira, ", "Pues mira, ", "Venga, ", "Anda, ", "Bueno, ",
    "Jo, ", "Ostras, ", "Pues, ", "Toma, ",
]
VOCATIVOS_CORTOS = ["AI-ku", "Oye, AI-ku", "Mira, AI-ku", "Escucha, AI-ku",
                    "Anda, AI-ku", "AI-ku, escucha"]
def decorar(rng, msgs):
    """Añade variedad superficial sin alterar la semántica de persona."""
    msgs = [dict(t) for t in msgs]
    primero = msgs[0]
    ultimo = msgs[-1]

    # Vocativo dirigido a AI-ku en el primer turno de usuario
    if (primero["role"] == "user" and "AI-ku" not in primero["content"]
            and rng.random() < 0.5):
        primero["content"] = rng.choice(VOCATIVOS_CORTOS) + ", " + primero["content"]

    # Coletilla inicial en el primer turno de usuario (si no lleva vocativo ya)
    if (primero["role"] == "user" and rng.random() < 0.4
            and not primero["content"].startswith(tuple(VOCATIVOS_CORTOS))):
        primero["content"] = rng.choice(COLETILLAS_INICIO_USUARIO) + primero["content"]

    # Coletilla final de AI-ku (si el último turno acaba en punto o admiración)
    if (ultimo["role"] == "assistant" and ultimo["content"][-1] in ".!"
            and rng.random() < 0.5):
        ultimo["content"] = ultimo["content"] + " " + rng.choice(AIKU_CIERRES)

    return msgs


def clave(convo):
    return "\x00".join(t["role"] + "\x01" + t["content"] for t in convo)


def generar_fichero(rng, nombre, objetivo, grupos, visto, fichero_resumen):
    ruta = os.path.join(OUTDIR, nombre)
    modo = "a"
    hechos = 0
    if os.path.exists(ruta):
        with open(ruta, encoding="utf-8") as fh:
            for linea in fh:
                linea = linea.strip()
                if not linea:
                    continue
                try:
                    obj = json.loads(linea)
                    visto.add(clave(obj["conversation"]))
                    hechos += 1
                except Exception:
                    pass
    else:
        modo = "w"

    pool_plano = []
    for grupo, gens, peso in grupos:
        pool_plano.extend([(grupo, g) for g in gens] * int(peso * 10 + 1))

    fallos_gen = {}
    intentos = 0
    max_intentos = objetivo * 400 + 20000
    with open(ruta, modo, encoding="utf-8") as fh:
        while hechos < objetivo and intentos < max_intentos:
            intentos += 1
            grupo, gen = rng.choice(pool_plano)
            try:
                msgs, m = gen(rng)
            except Exception as e:
                fichero_resumen.write("ERROR %s: %s\n" % (gen.__name__, e))
                continue
            msgs = decorar(rng, msgs)
            err = validar_conversacion(msgs)
            if err:
                fallos_gen[gen.__name__] = fallos_gen.get(gen.__name__, 0) + 1
                if fallos_gen[gen.__name__] > 40:
                    pool_plano = [p for p in pool_plano if p[1] is not gen]
                    fichero_resumen.write("AGOTADO %s (%s)\n" % (gen.__name__, err))
                continue
            k = clave(msgs)
            if k in visto:
                fallos_gen[gen.__name__] = fallos_gen.get(gen.__name__, 0) + 1
                if fallos_gen[gen.__name__] > 40:
                    pool_plano = [p for p in pool_plano if p[1] is not gen]
                    fichero_resumen.write("AGOTADO %s (duplicados)\n" % gen.__name__)
                continue
            visto.add(k)
            fallos_gen[gen.__name__] = 0
            hechos += 1
            m = dict(m)
            m["id"] = "SCPD-%s-%06d" % (nombre.replace("perspective_", "").replace(".jsonl", ""), hechos)
            m["language"] = "es-ES"
            m["category"] = grupo
            registro = {"id": m["id"], "category": m["category"],
                        "subcategory": m["subcategory"],
                        "difficulty": m["difficulty"], "turns": m["turns"],
                        "skills": m["skills"], "language": m["language"],
                        "conversation": msgs}
            fh.write(json.dumps(registro, ensure_ascii=False) + "\n")
            if hechos % 5000 == 0:
                print("  %s: %d/%d (intentos %d)" % (nombre, hechos, objetivo, intentos),
                      flush=True)
    return hechos


def main():
    seed = 20260801
    if "--seed" in sys.argv:
        seed = int(sys.argv[sys.argv.index("--seed") + 1])
    solo = None
    if "--archivo" in sys.argv:
        solo = sys.argv[sys.argv.index("--archivo") + 1]

    os.makedirs(OUTDIR, exist_ok=True)
    rng = random.Random(seed)
    visto = set()
    resumen = open(os.path.join(OUTDIR, "_generacion.log"), "w", encoding="utf-8")

    print("SCPD: objetivo total %d ejemplos" % TOTAL, flush=True)
    t0 = time.time()
    total_hechos = 0
    for nombre, (objetivo, grupos) in FICHEROS.items():
        if solo and nombre != solo:
            continue
        print("Generando %s..." % nombre, flush=True)
        n = generar_fichero(rng, nombre, objetivo, grupos, visto, resumen)
        total_hechos += n
        print("  %s -> %d ejemplos" % (nombre, n), flush=True)
    resumen.close()
    print("TOTAL: %d ejemplos en %.1f s" % (total_hechos, time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
