# SCPD — Spanish Conversational Perspective Dataset

**Spanish Conversational Perspective Dataset (SCPD)** es un conjunto de datos de
entrenamiento supervisado (SFT) de **250.000 ejemplos únicos**, íntegramente en
**castellano de España (es-ES)**, diseñado para enseñar a los modelos de lenguaje
conversacionales un seguimiento robusto de la **perspectiva conversacional**:
quién habla, a quién se refiere «yo», a quién se refiere «tú», qué significan
«me», «te», «nos», «os» en cada turno, y cómo se mantiene la identidad de las
entidades a lo largo de conversaciones largas.

> «¿Sabes qué **he** hecho?» → «No, ¿qué **has** hecho?»
>
> El modelo debe entender que «he hecho» = primera persona = **el usuario**,
> y que «has hecho» = segunda persona = **el usuario**, dicho por la asistente.
> «Yo» siempre es quien habla en el turno actual; «tú» es la persona a la que
> se habla.

## La asistente: AI-ku

La asistente representada en el dataset es **AI-ku**, una entidad de IA de
**género femenino**:

- Cuando AI-ku habla de sí misma en primera persona: *yo, me, mí, mi, conmigo*.
- Cuando otra persona habla de AI-ku en tercera persona: *ella, la, su, suya,
  con ella, de ella, para ella*.
- **AI-ku nunca debe ser referida como «él»** cuando es el referente previsto.

El dataset enseña explícitamente el contraste:

| AI-ku hablando de sí misma | El usuario hablando de AI-ku |
|---|---|
| «Yo soy AI-ku.» | «Ella es AI-ku.» |
| «He aprendido algo nuevo.» | «Su respuesta me ayudó mucho.» |
| «Me gusta ayudarte.» | «Hablé con ella ayer.» |

## Estructura

```
SCPD/
├── datasets/
│   ├── perspective_basic.jsonl         55.000   (YO/TÚ explícitos e implícitos, sujetos elididos)
│   ├── perspective_pronouns.jsonl      67.500   (ME/TE/MÍ/TI 39.400 + NOSOTROS/VOSOTROS 28.100)
│   ├── perspective_coreference.jsonl   27.500   (él/ella/ellos/ellas, lo/la/le/les, su)
│   ├── perspective_memory.jsonl        17.500   (memoria conversacional, hechos recordados)
│   ├── perspective_multiturn.jsonl     27.500   (conversaciones naturales de 6-10 turnos)
│   ├── perspective_deixis.jsonl        12.500   (aquí/allí, ayer/hoy/mañana, este/ese/aquel)
│   ├── perspective_ambiguity.jsonl     12.500   (referencias ambiguas y su gestión)
│   ├── perspective_long_context.jsonl  17.500   (8-14 turnos, antecedentes muy lejanos)
│   └── perspective_adversarial.jsonl   12.500   (casos trampa y cadenas de referencias)
└── (esta documentación)
```

Total: **250.000 ejemplos**, todos únicos (sin duplicados, sin plantillas
idénticas cambiando solo nombres; la variación cubre sintaxis, vocabulario,
longitud, contexto, número de hablantes, dificultad, registro y tema).

## Formato

Ficheros JSONL — una línea = un objeto JSON válido, listo para SFT:

```json
{"id": "SCPD-basic-000123", "category": "basica", "subcategory": "yo_tu_hecho",
 "difficulty": "basica", "turns": 2,
 "skills": ["primera_persona_usuario", "segunda_persona_asistente", "sujeto_implicito"],
 "language": "es-ES",
 "conversation": [
   {"role": "user", "content": "¿Sabes qué he hecho?"},
   {"role": "assistant", "content": "No, ¿qué has hecho?"}
 ]}
```

Campos:
- `id`: identificador único `SCPD-<fichero>-<n>`.
- `category` / `subcategory`: taxonomía fina (ver estadísticas más abajo).
- `difficulty`: `basica` (125.241), `media` (80.152), `alta` (44.607).
- `turns`: 2 (183.590), 3 (531), 4 (15.764), 6 (3.683), 8 (30.279),
  10 (7.411), 12 (7.262), 14 (1.480).
- `skills`: etiquetas de habilidad que trabaja el ejemplo
  (p. ej. `me_usuario`, `te_asistente`, `ella_ai_ku`, `antecedente_lejano`).
- `language`: siempre `es-ES`.
- `conversation`: lista de turnos `user`/`assistant`.

## Distribución por categorías

| Categoría del pliego de condiciones | Objetivo | SCPD |
|---|---|---|
| YO / TÚ (incl. sujetos implícitos) | 20 % | 22,0 % (55.000) |
| ME / TE / MÍ / TI | 15 % | 15,8 % (39.424) |
| NOSOTROS / NOS / NUESTRO | 10 % | 11,2 % (28.076) |
| Sujetos implícitos y conjugación | 10 % | (incluido en básica) |
| Correferencia | 10 % | 11,0 % (27.500) |
| Conversaciones multiturno | 10 % | 11,0 % (27.500) |
| Memoria conversacional | 10 % | 7,0 % (17.500) + 7,0 % contexto largo |
| Deixis | 5 % | 5,0 % (12.500) |
| Ambigüedad | 5 % | 5,0 % (12.500) |
| Casos adversariales | 5 % | 5,0 % (12.500) |

## Reglas de perspectiva que enseña el dataset

1. **«yo» = quien habla en el turno actual.** No hay un «yo» fijo: el «yo» del
   usuario es el usuario; el «yo» de AI-ku es AI-ku. Nunca se hardcodea
   «yo = asistente» ni «yo = usuario».
2. **«tú» = la persona a la que se habla.** El usuario trata a AI-ku de «tú»;
   AI-ku trata al usuario de «tú». Cada uno usa «tú» para el otro.
3. **«me» = quien habla; «te» = a quien se habla.** «¿Sabes qué me ha pasado?»
   → «No, ¿qué te ha pasado?» (me = usuario, te = usuario). La inversa
   («me» = AI-ku, «te» = AI-ku) también se entrena con las mismas estructuras.
4. **Perspectiva invertida.** Pares especulares: usuario→asistente y
   asistente→usuario con las mismas formas lingüísticas y referentes opuestos.
5. **Sujetos elididos.** «He terminado el informe» → «¿Has terminado?»; el
   modelo infiere la persona por la conjugación, no por el contexto temático.
6. **AI-ku es femenina.** Ella = AI-ku en tercera persona; AI-ku se refiere a sí
   misma con «yo/me/mí/mi». Nunca «él».
7. **Ambigüedad honesta.** Si el contexto no resuelve una referencia («María
   habló con AI-ku. Ella estaba cansada»), la respuesta correcta reconoce la
   ambigüedad en lugar de alucinar un referente. Se distinguen referencias
   resolubles, probables, ambiguas e irresolubles.
8. **Memoria y referencias lejanas.** Entidades introducidas al principio de
   conversaciones de 8-14 turnos se recuperan al final sin confundirse con los
   hablantes ni con entidades intermedias.
9. **Vosotros, no ustedes.** El plural de segunda persona es «vosotros/vosotras»
   (España), con «os», «vuestro», «habéis», etc.

## Control de calidad

Cada ejemplo se valida antes de incluirse:

- Respuesta a las 12 preguntas de control del pliego (quién habla, quién es
  «yo», quién es «tú», quién es «me», quién es «te», quién ejecuta cada acción,
  persona gramatical de cada verbo, género de AI-ku, ambigüedad, etc.).
- Sin placeholders sin sustituir, sin dobles espacios, comillas «» balanceadas.
- Sin palabras inglesas ni rasgos del español de América (p. ej. «ustedes»
  como plural de segunda persona, «vos», «pibe», etc.).
- Deduplicación global: 250.000 claves de conversación únicas.
- Concordancia verificada por conjugador propio de 271 verbos del español de
  España (formas regulares e irregulares, subjuntivos, gerundios, participios).

Checksum del corpus (SHA-256): `5d3fcc4bf6ec587c3cbae210ff46a22d22aca1bd05642a21b12fdb25b92c89ad`

## Uso en SFT

Los ficheros se pueden convertir directamente al formato de chat del modelo
(p. ej. `chat_template` de Hugging Face). Cada línea contiene una conversación
completa `user`/`assistant`; en SFT se entrena la respuesta de la asistente
condicionada al historial previo. El dataset es general: sirve para cualquier
LLM conversacional y es especialmente adecuado para modelos pequeños
(p. ej. Nemotron 3 Nano) que necesitan ejemplos explícitos de perspectiva.

Ejemplo de partición sugerida: 95 % entrenamiento / 5 % validación,
manteniendo la proporción por `category`.

## Reproducibilidad

El generador está en `tools/`:

- `scpd_verbos.py` — léxico y conjugador (271 verbos).
- `scpd_pools.py` — inventarios (nombres, lugares, objetos, expresiones).
- `scpd_plantillas_a.py` / `scpd_plantillas_b.py` — 190+ familias de plantillas.
- `scpd_generar.py` — generación, validación y deduplicación:
  `python3 tools/scpd_generar.py --seed 20260801`

## Licencia

Apache License 2.0 (véase `LICENSE`).
