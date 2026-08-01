# -*- coding: utf-8 -*-
"""
scpd_verbos.py — Léxico verbal del SCPD (Spanish Conversational Perspective Dataset).

Conjugador para el español de España. Cada verbo se define con su tipo
("ar", "er", "ir") y un diccionario de formas irregulares ("ov").
La función `formas(verbo)` devuelve un dict con todas las formas necesarias
para las plantillas del generador.
"""

def _v(tipo, **ov):
    return {"tipo": tipo, "ov": ov}

# Formas irregulares de subjuntivo presente (tú) que no se derivan de tu_pres.
SUBJ_TU_IRREG = {
    "ser": "seas", "ir": "vayas", "estar": "estés", "haber": "hayas",
    "saber": "sepas", "ver": "veas", "oír": "oigas", "traer": "traigas",
    "caer": "caigas", "hacer": "hagas", "poner": "pongas", "salir": "salgas",
    "venir": "vengas", "tener": "tengas", "decir": "digas", "seguir": "sigas",
    "conseguir": "consigas", "perseguir": "persigas", "elegir": "elijas",
    "corregir": "corrijas", "reír": "rías", "sonreír": "sonrías", "freír": "frías",
    "conocer": "conozcas", "ofrecer": "ofrezcas", "agradecer": "agradezcas",
    "parecer": "parezcas", "nacer": "nazcas", "crecer": "crezcas",
    "pertenecer": "pertenezcas", "carecer": "carezcas", "merecer": "merezcas",
    "reconocer": "reconozcas", "aparecer": "aparezcas", "desaparecer": "desaparezcas",
    "traducir": "traduzcas", "conducir": "conduzcas", "producir": "produzcas",
    "reducir": "reduzcas", "introducir": "introduzcas", "lucir": "luzcas",
    "coger": "cojas", "recoger": "recojas", "escoger": "escojas",
    "proteger": "protejas", "dirigir": "dirijas", "fingir": "finjas",
    "distinguir": "distingas", "caber": "quepas", "valer": "valgas",
    "suponer": "supongas", "proponer": "propongas", "componer": "compongas",
    "exponer": "expongas", "disponer": "dispongas", "mantener": "mantengas",
    "contener": "contengas", "obtener": "obtengas", "sostener": "sostengas",
    "detener": "detengas",
    "dar": "des",
}

SUBJ_NOS_IRREG = {
    "ser": "seamos", "ir": "vayamos", "estar": "estemos", "haber": "hayamos",
    "saber": "sepamos", "ver": "veamos", "oír": "oigamos", "traer": "traigamos",
    "caer": "caigamos", "hacer": "hagamos", "poner": "pongamos", "salir": "salgamos",
    "venir": "vengamos", "tener": "tengamos", "decir": "digamos", "seguir": "sigamos",
    "conseguir": "consigamos", "perseguir": "persigamos", "elegir": "elijamos",
    "corregir": "corrijamos", "reír": "riamos", "sonreír": "sonriamos", "freír": "friamos",
    "conocer": "conozcamos", "ofrecer": "ofrezcamos", "agradecer": "agradezcamos",
    "parecer": "parezcamos", "nacer": "nazcamos", "crecer": "crezcamos",
    "pertenecer": "pertenezcamos", "carecer": "carezcamos", "merecer": "merezcamos",
    "reconocer": "reconozcamos", "aparecer": "aparezcamos", "desaparecer": "desaparezcamos",
    "traducir": "traduzcamos", "conducir": "conduzcamos", "producir": "produzcamos",
    "reducir": "reduzcamos", "introducir": "introduzcamos", "lucir": "luzcamos",
    "coger": "cojamos", "recoger": "recojamos", "escoger": "escojamos",
    "proteger": "protejamos", "dirigir": "dirijamos", "fingir": "finjamos",
    "distinguir": "distingamos", "caber": "quepamos", "valer": "valgamos",
    "suponer": "supongamos", "proponer": "propongamos", "componer": "compongamos",
    "exponer": "expongamos", "disponer": "dispongamos", "mantener": "mantengamos",
    "contener": "contengamos", "obtener": "obtengamos", "sostener": "sostengamos",
    "detener": "detengamos",
    "dar": "demos",
    "oler": "huelamos",
}

# Gerundios irregulares (los demás se derivan por regla).
GER_IRREG = {
    "ir": "yendo", "ver": "viendo", "reír": "riendo", "sonreír": "sonriendo",
    "freír": "friendo", "poder": "pudiendo", "venir": "viniendo",
    "decir": "diciendo", "hacer": "haciendo", "sentir": "sintiendo",
    "dormir": "durmiendo", "morir": "muriendo", "pedir": "pidiendo",
    "servir": "sirviendo", "seguir": "siguiendo", "conseguir": "consiguiendo", "perseguir": "persiguiendo",
    "corregir": "corrigiendo", "elegir": "eligiendo", "repetir": "repitiendo",
    "preferir": "prefiriendo", "divertir": "divirtiendo", "mentir": "mintiendo",
    "hervir": "hirviendo", "convertir": "convirtiendo", "sugerir": "sugiriendo",
    "vestir": "vistiendo", "despedir": "despidiendo", "medir": "midiendo",
    "impedir": "impidiendo", "tener": "teniendo", "poner": "poniendo",
    "salir": "saliendo", "traer": "trayendo", "oler": "oliendo",
    "soler": "soliendo", "valer": "valiendo", "caber": "cabiendo",
    "saber": "sabiendo", "querer": "queriendo", "ser": "siendo",
    "estar": "estando", "haber": "habiendo", "dar": "dando",
    "caer": "cayendo", "leer": "leyendo", "creer": "creyendo",
    "poseer": "poseyendo", "oír": "oyendo", "huir": "huyendo",
    "construir": "construyendo", "destruir": "destruyendo", "incluir": "incluyendo",
    "influir": "influyendo", "sustituir": "sustituyendo", "concluir": "concluyendo",
    "traducir": "traduciendo", "conducir": "conduciendo", "producir": "produciendo",
    "reducir": "reduciendo", "introducir": "introduciendo", "dirigir": "dirigiendo",
    "fingir": "fingiendo", "distinguir": "distinguiendo", "coger": "cogiendo",
    "recoger": "recogiendo", "escoger": "escogiendo", "proteger": "protegiendo",
    "conocer": "conociendo", "ofrecer": "ofreciendo", "agradecer": "agradeciendo",
    "parecer": "pareciendo", "nacer": "naciendo", "crecer": "creciendo",
    "pertenecer": "perteneciendo", "carecer": "careciendo", "merecer": "mereciendo",
    "reconocer": "reconociendo", "aparecer": "apareciendo", "desaparecer": "desapareciendo",
    "suponer": "suponiendo", "mantener": "manteniendo", "contener": "conteniendo",
    "obtener": "obteniendo", "sostener": "sosteniendo", "detener": "deteniendo",
    "proponer": "proponiendo", "componer": "componiendo", "exponer": "exponiendo",
    "disponer": "disponiendo", "andar": "andando", "volver": "volviendo",
    "devolver": "devolviendo", "mover": "moviendo", "morder": "mordiendo",
    "entender": "entendiendo", "perder": "perdiendo", "encender": "encendiendo",
    "defender": "defendiendo", "descender": "descendiendo", "resolver": "resolviendo",
    "envolver": "envolviendo", "jugar": "jugando", "empezar": "empezando",
    "comenzar": "comenzando", "encontrar": "encontrando", "recordar": "recordando",
    "pensar": "pensando", "probar": "probando", "mostrar": "mostrando",
    "contar": "contando", "soñar": "soñando", "acordar": "acordando",
    "volar": "volando", "costar": "costando", "colgar": "colgando",
    "rodar": "rodando", "sonar": "sonando", "almorzar": "almorzando",
    "merendar": "merendando", "sembrar": "sembrando", "sentar": "sentando",
    "despertar": "despertando", "cerrar": "cerrando", "regar": "regando",
    "fregar": "fregando", "enviar": "enviando", "confiar": "confiando",
}

VERBOS = {
    # ---------------- AR regulares ----------------
    "hablar": _v("ar"),
    "trabajar": _v("ar"),
    "comprar": _v("ar"),
    "cocinar": _v("ar"),
    "preparar": _v("ar"),
    "terminar": _v("ar"),
    "cambiar": _v("ar"),
    "olvidar": _v("ar"),
    "ayudar": _v("ar"),
    "estudiar": _v("ar"),
    "necesitar": _v("ar"),
    "usar": _v("ar"),
    "mirar": _v("ar"),
    "llamar": _v("ar"),
    "esperar": _v("ar"),
    "viajar": _v("ar"),
    "entrar": _v("ar"),
    "pasar": _v("ar"),
    "dejar": _v("ar"),
    "arreglar": _v("ar"),
    "limpiar": _v("ar"),
    "ordenar": _v("ar"),
    "planear": _v("ar"),
    "aprender": _v("er"),
    "imaginar": _v("ar"),
    "crear": _v("ar"),
    "diseñar": _v("ar"),
    "publicar": _v("ar", yo_ind="publiqué"),
    "acabar": _v("ar"),
    "lograr": _v("ar"),
    "escuchar": _v("ar"),
    "solucionar": _v("ar"),

    "organizar": _v("ar", yo_ind="organicé"),
    "cancelar": _v("ar"),
    "presentar": _v("ar"),
    "firmar": _v("ar"),
    "descargar": _v("ar", yo_ind="descargué"),
    "guardar": _v("ar"),
    "instalar": _v("ar"),
    "borrar": _v("ar"),
    "ganar": _v("ar"),
    "cobrar": _v("ar"),
    "alquilar": _v("ar"),
    "reservar": _v("ar"),
    "apuntar": _v("ar"),
    "matricular": _v("ar"),
    "levantar": _v("ar"),
    "duchar": _v("ar"),
    "desayunar": _v("ar"),
    "cenar": _v("ar"),
    "pasear": _v("ar"),
    "caminar": _v("ar"),
    "nadar": _v("ar"),
    "bailar": _v("ar"),
    "cantar": _v("ar"),
    "dibujar": _v("ar"),
    "pintar": _v("ar"),
    "cortar": _v("ar"),
    "pelar": _v("ar"),
    "mezclar": _v("ar"),
    "planchar": _v("ar"),
    "podar": _v("ar"),
    "facturar": _v("ar"),
    "estacionar": _v("ar"),
    "decorar": _v("ar"),
    "reformar": _v("ar"),
    "montar": _v("ar"),
    "empujar": _v("ar"),
    "tirar": _v("ar"),
    "archivar": _v("ar"),
    "escanear": _v("ar"),
    "grabar": _v("ar"),
    "encargar": _v("ar", yo_ind="encargué"),
    "ahorrar": _v("ar"),
    "celebrar": _v("ar"),
    "felicitar": _v("ar"),
    "invitar": _v("ar"),
    "visitar": _v("ar"),
    "acompañar": _v("ar"),
    "avisar": _v("ar"),
    "preguntar": _v("ar"),
    "contestar": _v("ar"),
    "explicar": _v("ar", yo_ind="expliqué"),
    "buscar": _v("ar", yo_ind="busqué"),
    "tocar": _v("ar", yo_ind="toqué"),
    "sacar": _v("ar", yo_ind="saqué"),
    "secar": _v("ar", yo_ind="sequé"),
    "chocar": _v("ar", yo_ind="choqué"),
    "aparcar": _v("ar", yo_ind="aparqué"),
    "llegar": _v("ar", yo_ind="llegué"),
    "pagar": _v("ar", yo_ind="pagué"),
    "entregar": _v("ar", yo_ind="entregué"),
    "cargar": _v("ar", yo_ind="cargué"),
    "apagar": _v("ar", yo_ind="apagué"),
    "pegar": _v("ar", yo_ind="pegué"),
    "colgar": _v("ar", yo_ind="colgué", yo_pres="cuelgo", tu_pres="cuelgas", el_pres="cuelga", ellos_pres="cuelgan"),
    "rogar": _v("ar", yo_ind="rogué", yo_pres="ruego", tu_pres="ruegas", el_pres="ruega", ellos_pres="ruegan"),
    "castigar": _v("ar", yo_ind="castigué"),
    "obligar": _v("ar", yo_ind="obligué"),
    "atacar": _v("ar", yo_ind="ataqué"),
    "actualizar": _v("ar", yo_ind="actualicé"),
    "utilizar": _v("ar", yo_ind="utilicé"),
    "cruzar": _v("ar", yo_ind="crucé"),
    "aterrizar": _v("ar", yo_ind="aterricé"),
    "realizar": _v("ar", yo_ind="realicé"),
    "analizar": _v("ar", yo_ind="analicé"),
    "especializar": _v("ar", yo_ind="especialicé"),
    "bautizar": _v("ar", yo_ind="bauticé"),
    "almorzar": _v("ar", yo_ind="almorcé", yo_pres="almuerzo", tu_pres="almuerzas", el_pres="almuerza", ellos_pres="almuerzan"),
    "empezar": _v("ar", yo_ind="empecé", yo_pres="empiezo", tu_pres="empiezas", el_pres="empieza", ellos_pres="empiezan"),
    "comenzar": _v("ar", yo_ind="comencé", yo_pres="comienzo", tu_pres="comienzas", el_pres="comienza", ellos_pres="comienzan"),
    "merendar": _v("ar", yo_pres="meriendo", tu_pres="meriendas", el_pres="merienda", ellos_pres="meriendan"),
    "sembrar": _v("ar", yo_pres="siembro", tu_pres="siembras", el_pres="siembra", ellos_pres="siembran"),
    "sentar": _v("ar", yo_pres="siento", tu_pres="sientas", el_pres="sienta", ellos_pres="sientan"),
    "despertar": _v("ar", yo_pres="despierto", tu_pres="despiertas", el_pres="despierta", ellos_pres="despiertan"),
    "cerrar": _v("ar", yo_pres="cierro", tu_pres="cierras", el_pres="cierra", ellos_pres="cierran"),
    "fregar": _v("ar", yo_ind="fregué", yo_pres="friego", tu_pres="friegas", el_pres="friega", ellos_pres="friegan"),
    "regar": _v("ar", yo_ind="regué", yo_pres="riego", tu_pres="riegas", el_pres="riega", ellos_pres="riegan"),
    "encontrar": _v("ar", yo_pres="encuentro", tu_pres="encuentras", el_pres="encuentra", ellos_pres="encuentran"),
    "recordar": _v("ar", yo_pres="recuerdo", tu_pres="recuerdas", el_pres="recuerda", ellos_pres="recuerdan"),
    "pensar": _v("ar", yo_pres="pienso", tu_pres="piensas", el_pres="piensa", ellos_pres="piensan"),
    "probar": _v("ar", yo_pres="pruebo", tu_pres="pruebas", el_pres="prueba", ellos_pres="prueban"),
    "mostrar": _v("ar", yo_pres="muestro", tu_pres="muestras", el_pres="muestra", ellos_pres="muestran"),
    "contar": _v("ar", yo_pres="cuento", tu_pres="cuentas", el_pres="cuenta", ellos_pres="cuentan"),
    "soñar": _v("ar", yo_pres="sueño", tu_pres="sueñas", el_pres="sueña", ellos_pres="sueñan"),
    "acordar": _v("ar", yo_pres="acuerdo", tu_pres="acuerdas", el_pres="acuerda", ellos_pres="acuerdan"),
    "volar": _v("ar", yo_pres="vuelo", tu_pres="vuelas", el_pres="vuela", ellos_pres="vuelan"),
    "costar": _v("ar", yo_pres="cuesto", tu_pres="cuestas", el_pres="cuesta", ellos_pres="cuestan"),
    "sonar": _v("ar", yo_pres="sueno", tu_pres="suenas", el_pres="suena", ellos_pres="suenan"),
    "rodar": _v("ar", yo_pres="ruedo", tu_pres="ruedas", el_pres="rueda", ellos_pres="ruedan"),
    "jugar": _v("ar", yo_ind="jugué", yo_pres="juego", tu_pres="juegas", el_pres="juega", ellos_pres="juegan"),
    "enviar": _v("ar", yo_pres="envío", tu_pres="envías", el_pres="envía", ellos_pres="envían"),
    "confiar": _v("ar", yo_pres="confío", tu_pres="confías", el_pres="confía", ellos_pres="confían"),
    "fotografiar": _v("ar", yo_pres="fotografío", tu_pres="fotografías", el_pres="fotografía", ellos_pres="fotografían"),
    # ---------------- ER regulares ----------------
    "comer": _v("er"),
    "beber": _v("er"),
    "correr": _v("er"),
    "vender": _v("er"),
    "barrer": _v("er"),
    "coser": _v("er"),
    "tejer": _v("er"),
    "responder": _v("er"),
    "esconder": _v("er"),
    "meter": _v("er"),
    "prometer": _v("er"),
    "suceder": _v("er"),
    "romper": _v("er", pp="roto"),
    "leer": _v("er", yo_ind="leí", tu_ind="leíste", el_ind="leyó", nos_ind="leímos", vos_ind="leísteis", ellos_ind="leyeron", pp="leído"),
    "creer": _v("er", yo_ind="creí", tu_ind="creíste", el_ind="creyó", nos_ind="creímos", vos_ind="creísteis", ellos_ind="creyeron", pp="creído"),
    "poseer": _v("er", yo_ind="poseí", tu_ind="poseíste", el_ind="poseyó", nos_ind="poseímos", vos_ind="poseísteis", ellos_ind="poseyeron", pp="poseído"),
    "ver": _v("er", pp="visto", yo_pres="veo", tu_pres="ves", el_pres="ve", nos_pres="vemos", vos_pres="veis", ellos_pres="ven",
              yo_ind="vi", tu_ind="viste", el_ind="vio", nos_ind="vimos", vos_ind="visteis", ellos_ind="vieron",
              yo_imp="veía", tu_imp="veías", el_imp="veía"),
    "hacer": _v("er", pp="hecho", yo_pres="hago", tu_pres="haces", el_pres="hace", nos_pres="hacemos", vos_pres="hacéis", ellos_pres="hacen",
                yo_ind="hice", tu_ind="hiciste", el_ind="hizo", nos_ind="hicimos", vos_ind="hicisteis", ellos_ind="hicieron",
                yo_fut="haré", tu_fut="harás", el_fut="hará", nos_fut="haremos", vos_fut="haréis", ellos_fut="harán",
                yo_cond="haría", tu_cond="harías", el_cond="haría", nos_cond="haríamos", vos_cond="haríais"),
    "poder": _v("er", yo_pres="puedo", tu_pres="puedes", el_pres="puede", nos_pres="podemos", vos_pres="podéis", ellos_pres="pueden",
                yo_ind="pude", tu_ind="pudiste", el_ind="pudo", nos_ind="pudimos", vos_ind="pudisteis", ellos_ind="pudieron",
                yo_fut="podré", tu_fut="podrás", el_fut="podrá", nos_fut="podremos", vos_fut="podréis", ellos_fut="podrán",
                yo_cond="podría", tu_cond="podrías", el_cond="podría", nos_cond="podríamos", vos_cond="podríais"),
    "querer": _v("er", yo_pres="quiero", tu_pres="quieres", el_pres="quiere", nos_pres="queremos", vos_pres="queréis", ellos_pres="quieren",
                 yo_ind="quise", tu_ind="quisiste", el_ind="quiso", nos_ind="quisimos", vos_ind="quisisteis", ellos_ind="quisieron",
                 yo_fut="querré", tu_fut="querrás", el_fut="querrá", nos_fut="querremos", vos_fut="querréis", ellos_fut="querrán",
                 yo_cond="querría", tu_cond="querrías", el_cond="querría", nos_cond="querríamos", vos_cond="querríais"),
    "saber": _v("er", yo_pres="sé", tu_pres="sabes", el_pres="sabe", nos_pres="sabemos", vos_pres="sabéis", ellos_pres="saben",
                yo_ind="supe", tu_ind="supiste", el_ind="supo", nos_ind="supimos", vos_ind="supisteis", ellos_ind="supieron",
                yo_fut="sabré", tu_fut="sabrás", el_fut="sabrá", nos_fut="sabremos", vos_fut="sabréis", ellos_fut="sabrán",
                yo_cond="sabría", tu_cond="sabrías", el_cond="sabría", nos_cond="sabrías", vos_cond="sabríais"),
    "tener": _v("er", yo_pres="tengo", tu_pres="tienes", el_pres="tiene", nos_pres="tenemos", vos_pres="tenéis", ellos_pres="tienen",
                yo_ind="tuve", tu_ind="tuviste", el_ind="tuvo", nos_ind="tuvimos", vos_ind="tuvisteis", ellos_ind="tuvieron",
                yo_fut="tendré", tu_fut="tendrás", el_fut="tendrá", nos_fut="tendremos", vos_fut="tendréis", ellos_fut="tendrán",
                yo_cond="tendría", tu_cond="tendrías", el_cond="tendría", nos_cond="tendríamos", vos_cond="tendríais"),
    "poner": _v("er", pp="puesto", yo_pres="pongo", tu_pres="pones", el_pres="pone", nos_pres="ponemos", vos_pres="ponéis", ellos_pres="ponen",
                yo_ind="puse", tu_ind="pusiste", el_ind="puso", nos_ind="pusimos", vos_ind="pusisteis", ellos_ind="pusieron",
                yo_fut="pondré", tu_fut="pondrás", el_fut="pondrá", nos_fut="pondremos", vos_fut="pondréis", ellos_fut="pondrán",
                yo_cond="pondría", tu_cond="pondrías", el_cond="pondría", nos_cond="pondríamos", vos_cond="pondríais"),
    "traer": _v("er", pp="traído", yo_pres="traigo", tu_pres="traes", el_pres="trae", nos_pres="traemos", vos_pres="traéis", ellos_pres="traen",
                yo_ind="traje", tu_ind="trajiste", el_ind="trajo", nos_ind="trajimos", vos_ind="trajisteis", ellos_ind="trajeron"),
    "caer": _v("er", pp="caído", yo_pres="caigo", tu_pres="caes", el_pres="cae", nos_pres="caemos", vos_pres="caéis", ellos_pres="caen",
               yo_ind="caí", tu_ind="caíste", el_ind="cayó", nos_ind="caímos", vos_ind="caísteis", ellos_ind="cayeron"),
    "valer": _v("er", yo_pres="valgo", tu_pres="vales", el_pres="vale", nos_pres="valemos", vos_pres="valéis", ellos_pres="valen",
                yo_fut="valdré", tu_fut="valdrás", el_fut="valdrá", nos_fut="valdremos", vos_fut="valdréis", ellos_fut="valdrán",
                yo_cond="valdría", tu_cond="valdrías", el_cond="valdría", nos_cond="valdríamos", vos_cond="valdríais"),
    "caber": _v("er", yo_pres="quepo", tu_pres="cabes", el_pres="cabe", nos_pres="cabemos", vos_pres="cabéis", ellos_pres="caben",
                yo_ind="cupe", tu_ind="cupiste", el_ind="cupo", nos_ind="cupimos", vos_ind="cupisteis", ellos_ind="cupieron",
                yo_fut="cabré", tu_fut="cabrás", el_fut="cabrá", nos_fut="cabremos", vos_fut="cabréis", ellos_fut="cabrán",
                yo_cond="cabría", tu_cond="cabrías", el_cond="cabría", nos_cond="cabríamos", vos_cond="cabríais"),
    "oler": _v("er", yo_pres="huelo", tu_pres="hueles", el_pres="huele", nos_pres="olemos", vos_pres="oléis", ellos_pres="huelen"),
    "volver": _v("er", pp="vuelto", yo_pres="vuelvo", tu_pres="vuelves", el_pres="vuelve", nos_pres="volvemos", vos_pres="volvéis", ellos_pres="vuelven"),
    "devolver": _v("er", pp="devuelto", yo_pres="devuelvo", tu_pres="devuelves", el_pres="devuelve", nos_pres="devolvemos", vos_pres="devolvéis", ellos_pres="devuelven"),
    "envolver": _v("er", pp="envuelto", yo_pres="envuelvo", tu_pres="envuelves", el_pres="envuelve", nos_pres="envolvemos", vos_pres="envolvéis", ellos_pres="envuelven"),
    "resolver": _v("er", pp="resuelto", yo_pres="resuelvo", tu_pres="resuelves", el_pres="resuelve", nos_pres="resolvemos", vos_pres="resolvéis", ellos_pres="resuelven"),
    "mover": _v("er", yo_pres="muevo", tu_pres="mueves", el_pres="mueve", nos_pres="movemos", vos_pres="movéis", ellos_pres="mueven"),
    "morder": _v("er", yo_pres="muerdo", tu_pres="muerdes", el_pres="muerde", nos_pres="mordemos", vos_pres="mordéis", ellos_pres="muerden"),
    "soler": _v("er", yo_pres="suelo", tu_pres="sueles", el_pres="suele", nos_pres="solemos", vos_pres="soléis", ellos_pres="suelen"),
    "entender": _v("er", yo_pres="entiendo", tu_pres="entiendes", el_pres="entiende", nos_pres="entendemos", vos_pres="entendéis", ellos_pres="entienden"),
    "perder": _v("er", yo_pres="pierdo", tu_pres="pierdes", el_pres="pierde", nos_pres="perdemos", vos_pres="perdéis", ellos_pres="pierden"),
    "encender": _v("er", yo_pres="enciendo", tu_pres="enciendes", el_pres="enciende", nos_pres="encendemos", vos_pres="encendéis", ellos_pres="encienden"),
    "defender": _v("er", yo_pres="defiendo", tu_pres="defiendes", el_pres="defiende", nos_pres="defendemos", vos_pres="defendéis", ellos_pres="defienden"),
    "descender": _v("er", yo_pres="desciendo", tu_pres="desciendes", el_pres="desciende", nos_pres="descendemos", vos_pres="descendéis", ellos_pres="descienden"),
    "conocer": _v("er", yo_pres="conozco", tu_pres="conoces", el_pres="conoce", nos_pres="conocemos", vos_pres="conocéis", ellos_pres="conocen"),
    "parecer": _v("er", yo_pres="parezco", tu_pres="pareces", el_pres="parece", nos_pres="parecemos", vos_pres="parecéis", ellos_pres="parecen"),
    "ofrecer": _v("er", yo_pres="ofrezco", tu_pres="ofreces", el_pres="ofrece", nos_pres="ofrecemos", vos_pres="ofrecéis", ellos_pres="ofrecen"),
    "agradecer": _v("er", yo_pres="agradezco", tu_pres="agradeces", el_pres="agradece", nos_pres="agradecemos", vos_pres="agradecéis", ellos_pres="agradecen"),
    "merecer": _v("er", yo_pres="merezco", tu_pres="mereces", el_pres="merece", nos_pres="merecemos", vos_pres="merecéis", ellos_pres="merecen"),
    "reconocer": _v("er", yo_pres="reconozco", tu_pres="reconoces", el_pres="reconoce", nos_pres="reconocemos", vos_pres="reconocéis", ellos_pres="reconocen"),
    "aparecer": _v("er", yo_pres="aparezco", tu_pres="apareces", el_pres="aparece", nos_pres="aparecemos", vos_pres="aparecéis", ellos_pres="aparecen"),
    "desaparecer": _v("er", yo_pres="desaparezco", tu_pres="desapareces", el_pres="desaparece", nos_pres="desaparecemos", vos_pres="desaparecéis", ellos_pres="desaparecen"),
    "nacer": _v("er", yo_pres="nazco", tu_pres="naces", el_pres="nace", nos_pres="nacemos", vos_pres="nacéis", ellos_pres="nacen"),
    "crecer": _v("er", yo_pres="crezco", tu_pres="creces", el_pres="crece", nos_pres="crecemos", vos_pres="crecéis", ellos_pres="crecen"),
    "pertenecer": _v("er", yo_pres="pertenezco", tu_pres="perteneces", el_pres="pertenece", nos_pres="pertenecemos", vos_pres="pertenecéis", ellos_pres="pertenecen"),
    "carecer": _v("er", yo_pres="carezco", tu_pres="careces", el_pres="carece", nos_pres="carecemos", vos_pres="carecéis", ellos_pres="carecen"),
    "suponer": _v("er", pp="supuesto", yo_pres="supongo", tu_pres="supones", el_pres="supone", nos_pres="suponemos", vos_pres="suponéis", ellos_pres="suponen",
                  yo_ind="supuse", tu_ind="supusiste", el_ind="supuso", nos_ind="supusimos", vos_ind="supusisteis", ellos_ind="supusieron",
                  yo_fut="supondré", tu_fut="supondrás", el_fut="supondrá", nos_fut="supondremos", vos_fut="supondréis", ellos_fut="supondrán",
                  yo_cond="supondría", tu_cond="supondrías", el_cond="supondría", nos_cond="supondríamos", vos_cond="supondríais"),
    "proponer": _v("er", pp="propuesto", yo_pres="propongo", tu_pres="propones", el_pres="propone", nos_pres="proponemos", vos_pres="proponéis", ellos_pres="proponen",
                   yo_ind="propuse", tu_ind="propusiste", el_ind="propuso", nos_ind="propusimos", vos_ind="propusisteis", ellos_ind="propusieron",
                   yo_fut="propondré", tu_fut="propondrás", el_fut="propondrá", nos_fut="propondremos", vos_fut="propondréis", ellos_fut="propondrán",
                   yo_cond="propondría", tu_cond="propondrías", el_cond="propondría", nos_cond="propondríamos", vos_cond="propondríais"),
    "componer": _v("er", pp="compuesto", yo_pres="compongo", tu_pres="compones", el_pres="compone", nos_pres="componemos", vos_pres="componéis", ellos_pres="componen",
                   yo_ind="compuse", tu_ind="compusiste", el_ind="compuso", nos_ind="compusimos", vos_ind="compusisteis", ellos_ind="compusieron",
                   yo_fut="compondré", tu_fut="compondrás", el_fut="compondrá", nos_fut="compondremos", vos_fut="compondréis", ellos_fut="compondrán"),
    "exponer": _v("er", pp="expuesto", yo_pres="expongo", tu_pres="expones", el_pres="expone", nos_pres="exponemos", vos_pres="exponéis", ellos_pres="exponen",
                  yo_ind="expuse", tu_ind="expusiste", el_ind="expuso", nos_ind="expusimos", vos_ind="expusisteis", ellos_ind="expusieron",
                  yo_fut="expondré", tu_fut="expondrás", el_fut="expondrá", nos_fut="expondremos", vos_fut="expondréis", ellos_fut="expondrán"),
    "disponer": _v("er", pp="dispuesto", yo_pres="dispongo", tu_pres="dispones", el_pres="dispone", nos_pres="disponemos", vos_pres="disponéis", ellos_pres="disponen",
                   yo_ind="dispuse", tu_ind="dispusiste", el_ind="dispuso", nos_ind="dispusimos", vos_ind="dispusisteis", ellos_ind="dispusieron",
                   yo_fut="dispondré", tu_fut="dispondrás", el_fut="dispondrá", nos_fut="dispondremos", vos_fut="dispondréis", ellos_fut="dispondrán"),
    "mantener": _v("er", yo_pres="mantengo", tu_pres="mantienes", el_pres="mantiene", nos_pres="mantenemos", vos_pres="mantenéis", ellos_pres="mantienen",
                   yo_ind="mantuve", tu_ind="mantuviste", el_ind="mantuvo", nos_ind="mantuvimos", vos_ind="mantuvisteis", ellos_ind="mantuvieron",
                   yo_fut="mantendré", tu_fut="mantendrás", el_fut="mantendrá", nos_fut="mantendremos", vos_fut="mantendréis", ellos_fut="mantendrán",
                   yo_cond="mantendría", tu_cond="mantendrías", el_cond="mantendría", nos_cond="mantendríamos", vos_cond="mantendríais"),
    "contener": _v("er", yo_pres="contengo", tu_pres="contienes", el_pres="contiene", nos_pres="contenemos", vos_pres="contenéis", ellos_pres="contienen",
                   yo_ind="contuve", tu_ind="contuviste", el_ind="contuvo", nos_ind="contuvimos", vos_ind="contuvisteis", ellos_ind="contuvieron",
                   yo_fut="contendré", tu_fut="contendrás", el_fut="contendrá", nos_fut="contendremos", vos_fut="contendréis", ellos_fut="contendrán"),
    "obtener": _v("er", yo_pres="obtengo", tu_pres="obtienes", el_pres="obtiene", nos_pres="obtenemos", vos_pres="obtenéis", ellos_pres="obtienen",
                  yo_ind="obtuve", tu_ind="obtuviste", el_ind="obtuvo", nos_ind="obtuvimos", vos_ind="obtuvisteis", ellos_ind="obtuvieron",
                  yo_fut="obtendré", tu_fut="obtendrás", el_fut="obtendrá", nos_fut="obtendremos", vos_fut="obtendréis", ellos_fut="obtendrán"),
    "sostener": _v("er", yo_pres="sostengo", tu_pres="sostienes", el_pres="sostiene", nos_pres="sostenemos", vos_pres="sostenéis", ellos_pres="sostienen",
                   yo_ind="sostuve", tu_ind="sostuviste", el_ind="sostuvo", nos_ind="sostuvimos", vos_ind="sostuvisteis", ellos_ind="sostuvieron",
                   yo_fut="sostendré", tu_fut="sostendrás", el_fut="sostendrá", nos_fut="sostendremos", vos_fut="sostendréis", ellos_fut="sostendrán"),
    "detener": _v("er", yo_pres="detengo", tu_pres="detienes", el_pres="detiene", nos_pres="detenemos", vos_pres="detenéis", ellos_pres="detienen",
                  yo_ind="detuve", tu_ind="detuviste", el_ind="detuvo", nos_ind="detuvimos", vos_ind="detuvisteis", ellos_ind="detuvieron",
                  yo_fut="detendré", tu_fut="detendrás", el_fut="detendrá", nos_fut="detendremos", vos_fut="detendréis", ellos_fut="detendrán"),
    "andar": _v("er", yo_ind="anduve", tu_ind="anduviste", el_ind="anduvo", nos_ind="anduvimos", vos_ind="anduvisteis", ellos_ind="anduvieron"),
    "coger": _v("er", yo_pres="cojo", tu_pres="coges", el_pres="coge", nos_pres="cogemos", vos_pres="cogéis", ellos_pres="cogen"),
    "recoger": _v("er", yo_pres="recojo", tu_pres="recoges", el_pres="recoge", nos_pres="recogemos", vos_pres="recogéis", ellos_pres="recogen"),
    "escoger": _v("er", yo_pres="escojo", tu_pres="escoges", el_pres="escoge", nos_pres="escogemos", vos_pres="escogéis", ellos_pres="escogen"),
    "proteger": _v("er", yo_pres="protejo", tu_pres="proteges", el_pres="protege", nos_pres="protegemos", vos_pres="protegéis", ellos_pres="protegen"),
    "ser": _v("er", pp="sido", yo_pres="soy", tu_pres="eres", el_pres="es", nos_pres="somos", vos_pres="sois", ellos_pres="son",
              yo_ind="fui", tu_ind="fuiste", el_ind="fue", nos_ind="fuimos", vos_ind="fuisteis", ellos_ind="fueron",
              yo_imp="era", tu_imp="eras", el_imp="era", nos_imp="éramos", vos_imp="erais",
              yo_fut="seré", tu_fut="serás", el_fut="será", nos_fut="seremos", vos_fut="seréis", ellos_fut="serán",
              yo_cond="sería", tu_cond="serías", el_cond="sería", nos_cond="seríamos", vos_cond="seríais"),
    "estar": _v("er", pp="estado", yo_pres="estoy", tu_pres="estás", el_pres="está", nos_pres="estamos", vos_pres="estáis", ellos_pres="están",
                yo_ind="estuve", tu_ind="estuviste", el_ind="estuvo", nos_ind="estuvimos", vos_ind="estuvisteis", ellos_ind="estuvieron",
                yo_imp="estaba", tu_imp="estabas", el_imp="estaba", nos_imp="estábamos", vos_imp="estabais",
                yo_fut="estaré", tu_fut="estarás", el_fut="estará", nos_fut="estaremos", vos_fut="estaréis", ellos_fut="estarán",
                yo_cond="estaría", tu_cond="estarías", el_cond="estaría", nos_cond="estaríamos", vos_cond="estaríais"),
    "ir": _v("er", pp="ido", yo_pres="voy", tu_pres="vas", el_pres="va", nos_pres="vamos", vos_pres="vais", ellos_pres="van",
             yo_ind="fui", tu_ind="fuiste", el_ind="fue", nos_ind="fuimos", vos_ind="fuisteis", ellos_ind="fueron",
             yo_imp="iba", tu_imp="ibas", el_imp="iba", nos_imp="íbamos", vos_imp="ibais",
             yo_fut="iré", tu_fut="irás", el_fut="irá", nos_fut="iremos", vos_fut="iréis", ellos_fut="irán",
             yo_cond="iría", tu_cond="irías", el_cond="iría", nos_cond="iríamos", vos_cond="iríais"),
    "dar": _v("er", pp="dado", yo_pres="doy", tu_pres="das", el_pres="da", nos_pres="damos", vos_pres="dais", ellos_pres="dan",
              yo_ind="di", tu_ind="diste", el_ind="dio", nos_ind="dimos", vos_ind="disteis", ellos_ind="dieron",
              yo_imp="daba", tu_imp="dabas", el_imp="daba", nos_imp="dábamos", vos_imp="dabais",
              yo_fut="daré", tu_fut="darás", el_fut="dará", nos_fut="daremos", vos_fut="daréis", ellos_fut="darán",
              yo_cond="daría", tu_cond="darías", el_cond="daría", nos_cond="daríamos", vos_cond="daríais"),
    "haber": _v("er", pp="habido", yo_pres="he", tu_pres="has", el_pres="ha", nos_pres="hemos", vos_pres="habéis", ellos_pres="han",
                yo_fut="habré", tu_fut="habrás", el_fut="habrá", nos_fut="habremos", vos_fut="habréis", ellos_fut="habrán",
                yo_cond="habría", tu_cond="habrías", el_cond="habría", nos_cond="habríamos", vos_cond="habríais"),
    # ---------------- IR regulares ----------------
    "vivir": _v("ir"),
    "subir": _v("ir"),
    "recibir": _v("ir"),
    "decidir": _v("ir"),
    "partir": _v("ir"),
    "cumplir": _v("ir"),
    "discutir": _v("ir"),
    "existir": _v("ir"),
    "insistir": _v("ir"),
    "sufrir": _v("ir"),
    "admitir": _v("ir"),
    "ocurrir": _v("ir"),
    "permitir": _v("ir"),
    "añadir": _v("ir"),
    "compartir": _v("ir"),
    "escribir": _v("ir", pp="escrito"),
    "describir": _v("ir", pp="descrito"),
    "abrir": _v("ir", pp="abierto"),
    "cubrir": _v("ir", pp="cubierto"),
    "descubrir": _v("ir", pp="descubierto"),
    "imprimir": _v("ir", pp="impreso"),
    "fingir": _v("ir", yo_pres="finjo", tu_pres="finges", el_pres="finge", nos_pres="fingimos", vos_pres="fingís", ellos_pres="fingen"),
    "dirigir": _v("ir", yo_pres="dirijo", tu_pres="diriges", el_pres="dirige", nos_pres="dirigimos", vos_pres="dirigís", ellos_pres="dirigen"),
    "distinguir": _v("ir", yo_pres="distingo", tu_pres="distingues", el_pres="distingue", nos_pres="distinguimos", vos_pres="distinguís", ellos_pres="distinguen"),
    "corregir": _v("ir", yo_pres="corrijo", tu_pres="corriges", el_pres="corrige", nos_pres="corregimos", vos_pres="corregís", ellos_pres="corrigen",
                   el_ind="corrigió", ellos_ind="corrigieron"),
    "elegir": _v("ir", yo_pres="elijo", tu_pres="eliges", el_pres="elige", nos_pres="elegimos", vos_pres="elegís", ellos_pres="eligen",
                 el_ind="eligió", ellos_ind="eligieron"),
    "seguir": _v("ir", yo_pres="sigo", tu_pres="sigues", el_pres="sigue", nos_pres="seguimos", vos_pres="seguís", ellos_pres="siguen",
                 el_ind="siguió", ellos_ind="siguieron"),
    "conseguir": _v("ir", yo_pres="consigo", tu_pres="consigues", el_pres="consigue", nos_pres="conseguimos", vos_pres="conseguís", ellos_pres="consiguen",
                    el_ind="consiguió", ellos_ind="consiguieron"),
    "perseguir": _v("ir", yo_pres="persigo", tu_pres="persigues", el_pres="persigue", nos_pres="perseguimos", vos_pres="perseguís", ellos_pres="persiguen",
                    el_ind="persiguió", ellos_ind="persiguieron"),
    "pedir": _v("ir", yo_pres="pido", tu_pres="pides", el_pres="pide", nos_pres="pedimos", vos_pres="pedís", ellos_pres="piden",
                el_ind="pidió", ellos_ind="pidieron"),
    "servir": _v("ir", yo_pres="sirvo", tu_pres="sirves", el_pres="sirve", nos_pres="servimos", vos_pres="servís", ellos_pres="sirven",
                 el_ind="sirvió", ellos_ind="sirvieron"),
    "repetir": _v("ir", yo_pres="repito", tu_pres="repites", el_pres="repite", nos_pres="repetimos", vos_pres="repetís", ellos_pres="repiten",
                  el_ind="repitió", ellos_ind="repitieron"),
    "impedir": _v("ir", yo_pres="impido", tu_pres="impides", el_pres="impide", nos_pres="impedimos", vos_pres="impedís", ellos_pres="impiden",
                  el_ind="impidió", ellos_ind="impidieron"),
    "despedir": _v("ir", yo_pres="despido", tu_pres="despides", el_pres="despide", nos_pres="despedimos", vos_pres="despedís", ellos_pres="despiden",
                   el_ind="despidió", ellos_ind="despidieron"),
    "vestir": _v("ir", yo_pres="visto", tu_pres="vistes", el_pres="viste", nos_pres="vestimos", vos_pres="vestís", ellos_pres="visten",
                 el_ind="vistió", ellos_ind="vistieron"),
    "medir": _v("ir", yo_pres="mido", tu_pres="mides", el_pres="mide", nos_pres="medimos", vos_pres="medís", ellos_pres="miden",
                el_ind="midió", ellos_ind="midieron"),
    "reír": _v("ir", pp="reído", yo_pres="río", tu_pres="ríes", el_pres="ríe", nos_pres="reímos", vos_pres="reís", ellos_pres="ríen",
               yo_ind="reí", tu_ind="reíste", el_ind="rió", nos_ind="reímos", vos_ind="reísteis", ellos_ind="rieron"),
    "sonreír": _v("ir", pp="sonreído", yo_pres="sonrío", tu_pres="sonríes", el_pres="sonríe", nos_pres="sonreímos", vos_pres="sonreís", ellos_pres="sonríen",
                  yo_ind="sonreí", tu_ind="sonreíste", el_ind="sonrió", nos_ind="sonreímos", vos_ind="sonreísteis", ellos_ind="sonrieron"),
    "freír": _v("ir", pp="frito", yo_pres="frío", tu_pres="fríes", el_pres="fríe", nos_pres="freímos", vos_pres="freís", ellos_pres="fríen",
                yo_ind="freí", tu_ind="freíste", el_ind="frió", nos_ind="freímos", vos_ind="freísteis", ellos_ind="frieron"),
    "dormir": _v("ir", yo_pres="duermo", tu_pres="duermes", el_pres="duerme", nos_pres="dormimos", vos_pres="dormís", ellos_pres="duermen",
                 el_ind="durmió", ellos_ind="durmieron"),
    "morir": _v("ir", pp="muerto", yo_pres="muero", tu_pres="mueres", el_pres="muere", nos_pres="morimos", vos_pres="morís", ellos_pres="mueren",
                el_ind="murió", ellos_ind="murieron"),
    "sentir": _v("ir", yo_pres="siento", tu_pres="sientes", el_pres="siente", nos_pres="sentimos", vos_pres="sentís", ellos_pres="sienten",
                 el_ind="sintió", ellos_ind="sintieron"),
    "preferir": _v("ir", yo_pres="prefiero", tu_pres="prefieres", el_pres="prefiere", nos_pres="preferimos", vos_pres="preferís", ellos_pres="prefieren",
                   el_ind="prefirió", ellos_ind="prefirieron"),
    "divertir": _v("ir", yo_pres="divierto", tu_pres="diviertes", el_pres="divierte", nos_pres="divertimos", vos_pres="divertís", ellos_pres="divierten",
                   el_ind="divirtió", ellos_ind="divirtieron"),
    "mentir": _v("ir", yo_pres="miento", tu_pres="mientes", el_pres="miente", nos_pres="mentimos", vos_pres="mentís", ellos_pres="mienten",
                 el_ind="mintió", ellos_ind="mintieron"),
    "hervir": _v("ir", yo_pres="hiervo", tu_pres="hierves", el_pres="hierve", nos_pres="hervimos", vos_pres="hervís", ellos_pres="hierven",
                 el_ind="hirvió", ellos_ind="hirvieron"),
    "convertir": _v("ir", yo_pres="convierto", tu_pres="conviertes", el_pres="convierte", nos_pres="convertimos", vos_pres="convertís", ellos_pres="convierten",
                    el_ind="convirtió", ellos_ind="convirtieron"),
    "sugerir": _v("ir", yo_pres="sugiero", tu_pres="sugieres", el_pres="sugiere", nos_pres="sugerimos", vos_pres="sugerís", ellos_pres="sugieren",
                  el_ind="sugirió", ellos_ind="sugirieron"),
    "salir": _v("ir", yo_pres="salgo", tu_pres="sales", el_pres="sale", nos_pres="salimos", vos_pres="salís", ellos_pres="salen",
                yo_fut="saldré", tu_fut="saldrás", el_fut="saldrá", nos_fut="saldremos", vos_fut="saldréis", ellos_fut="saldrán",
                yo_cond="saldría", tu_cond="saldrías", el_cond="saldría", nos_cond="saldríamos", vos_cond="saldríais"),
    "venir": _v("ir", yo_pres="vengo", tu_pres="vienes", el_pres="viene", nos_pres="venimos", vos_pres="venís", ellos_pres="vienen",
                yo_ind="vine", tu_ind="viniste", el_ind="vino", nos_ind="vinimos", vos_ind="vinisteis", ellos_ind="vinieron",
                yo_fut="vendré", tu_fut="vendrás", el_fut="vendrá", nos_fut="vendremos", vos_fut="vendréis", ellos_fut="vendrán",
                yo_cond="vendría", tu_cond="vendrías", el_cond="vendría", nos_cond="vendríamos", vos_cond="vendríais"),
    "decir": _v("ir", pp="dicho", yo_pres="digo", tu_pres="dices", el_pres="dice", nos_pres="decimos", vos_pres="decís", ellos_pres="dicen",
                yo_ind="dije", tu_ind="dijiste", el_ind="dijo", nos_ind="dijimos", vos_ind="dijisteis", ellos_ind="dijeron",
                yo_fut="diré", tu_fut="dirás", el_fut="dirá", nos_fut="diremos", vos_fut="diréis", ellos_fut="dirán",
                yo_cond="diría", tu_cond="dirías", el_cond="diría", nos_cond="diríamos", vos_cond="diríais"),
    "oír": _v("ir", pp="oído", yo_pres="oigo", tu_pres="oyes", el_pres="oye", nos_pres="oímos", vos_pres="oís", ellos_pres="oyen",
              yo_ind="oí", tu_ind="oíste", el_ind="oyó", nos_ind="oímos", vos_ind="oísteis", ellos_ind="oyeron"),
    "huir": _v("ir", yo_pres="huyo", tu_pres="huyes", el_pres="huye", nos_pres="huimos", vos_pres="huís", ellos_pres="huyen",
               el_ind="huyó", ellos_ind="huyeron"),
    "construir": _v("ir", yo_pres="construyo", tu_pres="construyes", el_pres="construye", nos_pres="construimos", vos_pres="construís", ellos_pres="construyen",
                    el_ind="construyó", ellos_ind="construyeron"),
    "destruir": _v("ir", yo_pres="destruyo", tu_pres="destruyes", el_pres="destruye", nos_pres="destruimos", vos_pres="destruís", ellos_pres="destruyen",
                   el_ind="destruyó", ellos_ind="destruyeron"),
    "incluir": _v("ir", yo_pres="incluyo", tu_pres="incluyes", el_pres="incluye", nos_pres="incluimos", vos_pres="incluís", ellos_pres="incluyen",
                  el_ind="incluyó", ellos_ind="incluyeron"),
    "influir": _v("ir", yo_pres="influyo", tu_pres="influyes", el_pres="influye", nos_pres="infl uimos".replace(" ", ""), vos_pres="infl uís".replace(" ", ""), ellos_pres="influyen",
                  el_ind="influyó", ellos_ind="influyeron"),
    "sustituir": _v("ir", yo_pres="sustituyo", tu_pres="sustituyes", el_pres="sustituye", nos_pres="sustituimos", vos_pres="sustituís", ellos_pres="sustituyen",
                    el_ind="sustituyó", ellos_ind="sustituyeron"),
    "concluir": _v("ir", yo_pres="concluyo", tu_pres="concluyes", el_pres="concluye", nos_pres="concluimos", vos_pres="concluís", ellos_pres="concluyen",
                   el_ind="concluyó", ellos_ind="concluyeron"),
    "traducir": _v("ir", yo_pres="traduzco", tu_pres="traduces", el_pres="traduce", nos_pres="traducimos", vos_pres="traducís", ellos_pres="traducen",
                   yo_ind="traduje", tu_ind="tradujiste", el_ind="tradujo", nos_ind="tradujimos", vos_ind="tradujisteis", ellos_ind="tradujeron"),
    "conducir": _v("ir", yo_pres="conduzco", tu_pres="conduces", el_pres="conduce", nos_pres="conducimos", vos_pres="conducís", ellos_pres="conducen",
                   yo_ind="conduje", tu_ind="condujiste", el_ind="condujo", nos_ind="condujimos", vos_ind="condujisteis", ellos_ind="condujeron"),
    "producir": _v("ir", yo_pres="produzco", tu_pres="produces", el_pres="produce", nos_pres="producimos", vos_pres="producís", ellos_pres="producen",
                   yo_ind="produje", tu_ind="produjiste", el_ind="produjo", nos_ind="produjimos", vos_ind="produjisteis", ellos_ind="produjeron"),
    "reducir": _v("ir", yo_pres="reduzco", tu_pres="reduces", el_pres="reduce", nos_pres="reducimos", vos_pres="reducís", ellos_pres="reducen",
                  yo_ind="reduje", tu_ind="redujiste", el_ind="redujo", nos_ind="redujimos", vos_ind="redujisteis", ellos_ind="redujeron"),
    "introducir": _v("ir", yo_pres="introduzco", tu_pres="introduces", el_pres="introduce", nos_pres="introducimos", vos_pres="introducís", ellos_pres="introducen",
                     yo_ind="introduje", tu_ind="introdujiste", el_ind="introdujo", nos_ind="introdujimos", vos_ind="introdujisteis", ellos_ind="introdujeron"),
    "lucir": _v("ir", yo_pres="luzco", tu_pres="luces", el_pres="luce", nos_pres="lucimos", vos_pres="lucís", ellos_pres="lucen"),
}


def formas(verbo):
    """Devuelve el dict completo de formas para un verbo (infinitivo)."""
    d = VERBOS[verbo]
    t = d["tipo"]
    inf = verbo
    raiz = inf[:-2]
    f = {"inf": inf}

    # Presente de indicativo
    if t == "ar":
        f["yo_pres"], f["tu_pres"], f["el_pres"] = raiz + "o", raiz + "as", raiz + "a"
        f["nos_pres"], f["vos_pres"], f["ellos_pres"] = raiz + "amos", raiz + "áis", raiz + "an"
    elif t == "er":
        f["yo_pres"], f["tu_pres"], f["el_pres"] = raiz + "o", raiz + "es", raiz + "e"
        f["nos_pres"], f["vos_pres"], f["ellos_pres"] = raiz + "emos", raiz + "éis", raiz + "en"
    else:
        f["yo_pres"], f["tu_pres"], f["el_pres"] = raiz + "o", raiz + "es", raiz + "e"
        f["nos_pres"], f["vos_pres"], f["ellos_pres"] = raiz + "imos", raiz + "ís", raiz + "en"

    # Pretérito indefinido
    if t == "ar":
        f["yo_ind"], f["tu_ind"], f["el_ind"] = raiz + "é", raiz + "aste", raiz + "ó"
        f["nos_ind"], f["vos_ind"], f["ellos_ind"] = raiz + "amos", raiz + "asteis", raiz + "aron"
        if raiz.endswith("g"):
            f["yo_ind"] = raiz + "ué"
        elif raiz.endswith("c"):
            f["yo_ind"] = raiz + "qué"
        elif raiz.endswith("z"):
            f["yo_ind"] = raiz + "cé"
    else:
        f["yo_ind"], f["tu_ind"], f["el_ind"] = raiz + "í", raiz + "iste", raiz + "ió"
        f["nos_ind"], f["vos_ind"], f["ellos_ind"] = raiz + "imos", raiz + "isteis", raiz + "ieron"
        if raiz.endswith(("a", "e", "i", "o", "u")):
            f["el_ind"] = raiz + "yó"
            f["ellos_ind"] = raiz + "yeron"

    # Imperfecto
    f["yo_imp"], f["tu_imp"], f["el_imp"] = raiz + ("aba" if t == "ar" else "ía"), raiz + ("abas" if t == "ar" else "ías"), raiz + ("aba" if t == "ar" else "ía")
    f["nos_imp"], f["vos_imp"] = raiz + ("ábamos" if t == "ar" else "íamos"), raiz + ("abais" if t == "ar" else "íais")

    # Futuro y condicional (regulares)
    for pers, suf in (("yo", "é"), ("tu", "ás"), ("el", "á"), ("nos", "emos"), ("vos", "éis"), ("ellos", "án")):
        f[pers + "_fut"] = inf + suf
    for pers, suf in (("yo", "ía"), ("tu", "ías"), ("el", "ía"), ("nos", "íamos"), ("vos", "íais")):
        f[pers + "_cond"] = inf + suf

    # Participio y gerundio
    if t == "ar":
        f["pp"] = raiz + "ado"
    else:
        f["pp"] = raiz + "ido"
        if raiz.endswith(("a", "e", "i", "o", "u")):
            f["pp"] = raiz + "ído"
    f["ger"] = GER_IRREG.get(inf, raiz + ("ando" if t == "ar" else "iendo"))

    # Aplicar irregularidades explícitas (indicativo, participio, gerundio)
    f.update(d["ov"])

    # Subjuntivo presente (tú y nosotros), derivado de las formas finales
    if inf in SUBJ_TU_IRREG:
        f["subj_tu"] = SUBJ_TU_IRREG[inf]
    else:
        stem = f["yo_pres"][:-1]
        if t == "ar":
            if raiz.endswith("g"):
                f["subj_tu"] = stem + "ues"
            elif raiz.endswith("c"):
                f["subj_tu"] = stem[:-1] + "ques"
            elif raiz.endswith("z"):
                f["subj_tu"] = stem[:-1] + "ces"
            else:
                f["subj_tu"] = stem + "es"
        else:
            f["subj_tu"] = stem + "as"
    if inf in SUBJ_NOS_IRREG:
        f["subj_nos"] = SUBJ_NOS_IRREG[inf]
    elif t == "ar":
        raiz_subj = raiz
        if raiz.endswith("g"):
            raiz_subj = raiz + "u"
        elif raiz.endswith("c"):
            raiz_subj = raiz[:-1] + "qu"
        elif raiz.endswith("z"):
            raiz_subj = raiz[:-1] + "c"
        f["subj_nos"] = raiz_subj + "emos"
    elif t == "er":
        f["subj_nos"] = raiz + "amos"
    else:  # -ir: los verbos con cambio de raíz la elevan en subjuntivo
        e3 = f["ellos_ind"]
        if e3.endswith("ieron"):
            f["subj_nos"] = e3[:-5] + "amos"
        elif e3.endswith("eron"):
            f["subj_nos"] = e3[:-4] + "amos"
        else:
            f["subj_nos"] = raiz + "amos"

    # Subjuntivo imperfecto (él, tú y nosotros), derivado de ellos_ind
    stem = f["ellos_ind"][:-3]
    f["subjimp_el"] = stem + "ra"
    f["subjimp_tu"] = stem + "ras"
    f["subjimp_nos"] = stem[:-1] + ("á" if stem.endswith("a") else "é") + "ramos"

    return f
