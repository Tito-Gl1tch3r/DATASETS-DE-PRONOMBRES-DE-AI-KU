# -*- coding: utf-8 -*-
"""
scpd_pools.py — Pools de valores del SCPD.

Contiene los inventarios de nombres, lugares, objetos, adjetivos y
expresiones coloquiales del español de España usados por las plantillas.
"""

# ---------------------------------------------------------------------------
# Nombres propios (España)
# ---------------------------------------------------------------------------
HOMBRES = [
    "Álvaro", "Adrián", "Alberto", "Alejandro", "Andrés", "Antonio", "Bruno", "Carlos",
    "César", "Cristian", "Daniel", "David", "Diego", "Eduardo", "Emilio", "Enrique",
    "Fabián", "Fernando", "Francisco", "Gabriel", "Gonzalo", "Guillermo", "Héctor",
    "Hugo", "Ignacio", "Iker", "Iván", "Jaime", "Javier", "Jesús", "Joaquín", "Jorge",
    "José", "Juan", "Julio", "Luis", "Manuel", "Marcos", "Mario", "Miguel", "Nacho",
    "Nicolás", "Óscar", "Pablo", "Pedro", "Rafael", "Ramón", "Raúl", "Ricardo",
    "Roberto", "Rodrigo", "Rubén", "Salvador", "Samuel", "Santiago", "Sergio",
    "Tomás", "Vicente", "Víctor", "Xavier",
]

MUJERES = [
    "Alba", "Alejandra", "Alicia", "Amparo", "Ana", "Andrea", "Ariadna", "Beatriz",
    "Berta", "Blanca", "Carla", "Carmen", "Carolina", "Celia", "Clara", "Claudia",
    "Cristina", "Daniela", "Diana", "Elena", "Elisa", "Emma", "Esther", "Eva",
    "Gabriela", "Gema", "Gloria", "Helena", "Inés", "Irene", "Isabel", "Jana",
    "Julia", "Laura", "Laia", "Leire", "Lidia", "Lucía", "Luna", "Marta", "María",
    "Marina", "Mónica", "Nadia", "Natalia", "Nerea", "Nora", "Noelia", "Olga",
    "Paula", "Patricia", "Pilar", "Raquel", "Rocío", "Rosa", "Sandra", "Sara",
    "Sofía", "Teresa", "Valeria", "Vega", "Verónica", "Victoria", "Zoe",
]

APELLIDOS = [
    "García", "Rodríguez", "González", "Fernández", "López", "Martínez", "Sánchez",
    "Pérez", "Gómez", "Martín", "Jiménez", "Ruiz", "Hernández", "Díaz", "Moreno",
    "Muñoz", "Álvarez", "Romero", "Alonso", "Gutiérrez", "Navarro", "Torres",
    "Domínguez", "Vázquez", "Ramos", "Gil", "Ramírez", "Serrano", "Blanco",
    "Molina", "Morales", "Suárez", "Ortega", "Delgado", "Castro", "Ortiz",
    "Rubio", "Marín", "Sanz", "Iglesias", "Núñez", "Medina", "Garrido", "Cortés",
    "Castillo", "Santos", "Lozano", "Guerrero", "Cano", "Prieto", "Méndez",
    "Cruz", "Calvo", "Gallego", "Vidal", "León", "Márquez", "Herrera", "Peña",
    "Flores", "Cabrera", "Campos", "Vega", "Fuentes", "Carrasco", "Diez",
    "Reyes", "Caballero", "Nieto", "Aguilar", "Pascual", "Santana", "Herrero",
    "Montero", "Lorenzo", "Santiago", "Franco", "Vicente", "Soler",
]

# Nombres de pila usados como sujetos frecuentes con referencia lejana
# (evitar repeticiones dentro de un mismo ejemplo)

# ---------------------------------------------------------------------------
# Lugares (España) — con artículo cuando lo llevan
# ---------------------------------------------------------------------------
CIUDADES = [
    "Madrid", "Barcelona", "Valencia", "Sevilla", "Zaragoza", "Málaga", "Murcia",
    "Palma", "Las Palmas", "Bilbao", "Alicante", "Córdoba", "Valladolid", "Vigo",
    "Gijón", "L'Hospitalet", "Vitoria", "La Coruña", "Granada", "Elche", "Oviedo",
    "Badalona", "Cartagena", "Terrassa", "Jerez", "Sabadell", "Santa Cruz de Tenerife",
    "Móstoles", "Alcalá de Henares", "Pamplona", "Fuenlabrada", "Almería", "Leganés",
    "San Sebastián", "Burgos", "Santander", "Castellón", "Albacete", "Alcorcón",
    "Getafe", "Salamanca", "Logroño", "Huelva", "Badajoz", "Tarragona", "León",
    "Lleida", "Cádiz", "Marbella", "Toledo", "Jaén", "Ourense", "Cáceres",
]

BARRIOS = [
    "Lavapiés", "Malasaña", "Chueca", "Salamanca", "Chamberí", "Tetuán", "Carabanchel",
    "Vallecas", "Usera", "Ciudad Lineal", "Hortaleza", "Moncloa", "Retiro",
    "Sants", "Gràcia", "Poblenou", "Eixample", "El Raval", "Ciutat Vella",
    "Ruzafa", "El Cabanyal", "Triana", "Macarena", "El Arenal", "El Cabañal",
    "Albaicín", "Sacromonte", "El Born", "Ensanche", "Casco Viejo", "El Carmelo",
    "Gracia", "Villaverde", "San Blas", "La Latina", "Arganzuela",
]

COMUNIDADES = [
    "Andalucía", "Aragón", "Asturias", "Baleares", "Canarias", "Cantabria",
    "Castilla-La Mancha", "Castilla y León", "Cataluña", "Extremadura", "Galicia",
    "La Rioja", "Madrid", "Murcia", "Navarra", "País Vasco", "Comunidad Valenciana",
]

PAISES = [
    "Italia", "Francia", "Portugal", "Alemania", "Reino Unido", "Japón", "México",
    "Argentina", "Chile", "Perú", "Colombia", "Marruecos", "Egipto", "Turquía",
    "Grecia", "Polonia", "Holanda", "Bélgica", "Suiza", "Austria", "Irlanda",
    "Dinamarca", "Suecia", "Noruega", "Finlandia", "Estados Unidos", "Canadá",
    "Australia", "India", "China", "Corea del Sur", "Vietnam", "Tailandia",
    "Indonesia", "Brasil", "Uruguay", "Cuba", "República Dominicana",
]

# ---------------------------------------------------------------------------
# Objetos (con género y número para la concordancia)
# ---------------------------------------------------------------------------
OBJETOS_M = [
    "el proyecto", "el informe", "el documento", "el contrato", "el presupuesto",
    "el artículo", "el correo", "el mensaje", "el pedido", "el paquete",
    "el libro", "el curso", "el examen", "el trabajo", "el plan", "el viaje",
    "el coche", "el piso", "el teléfono", "el ordenador", "el portátil",
    "el móvil", "el programa", "el archivo", "el código", "el servidor",
    "el disco", "el problema", "el tema", "el debate", "el evento", "el concierto",
    "el partido", "el entrenamiento", "el menú", "el plato", "el regalo",
    "el juego", "el ejercicio", "el resumen", "el capítulo", "el episodio",
    "el artículo", "el puesto", "el cargo", "el impuesto", "el plazo",
    "el trámite", "el permiso", "el billete", "el vuelo", "el tren",
    "el autobús", "el metro", "el parking", "el barrio", "el mercado",
    "el supermercado", "el banco", "el hospital", "el gimnasio", "el parque",
    "el restaurante", "el teatro", "el cine", "el museo", "el taller",
    "el huerto", "el jardín", "el balcón", "el salón", "el baño", "el garaje",
    "el armario", "el escritorio", "el calendario", "el horario", "el sábado",
    "el domingo", "el lunes", "el martes", "el miércoles", "el jueves",
    "el viernes", "el precio", "el coste", "el saldo", "el ingreso", "el gasto",
    "el alquiler", "el descuento", "el cupón", "el enlace", "el adjunto",
    "el formato", "el borrador", "el aviso", "el recordatorio", "el mapa",
    "el plano", "el jardín", "el campo", "el pueblo", "el bar", "el chiringuito",
    "el festival", "el mercado", "el chalet", "el piso",
]

OBJETOS_F = [
    "la aplicación", "la tarea", "la reunión", "la entrevista", "la factura",
    "la reserva", "la cita", "la conferencia", "la presentación", "la clase",
    "la asignatura", "la carrera", "la beca", "la solicitud", "la propuesta",
    "la idea", "la decisión", "la pregunta", "la respuesta", "la duda",
    "la noticia", "la foto", "la imagen", "la página", "la web", "la base de datos",
    "la contraseña", "la cuenta", "la tarjeta", "la clave", "la lista",
    "la copia", "la versión", "la prueba", "la encuesta", "la estadística",
    "la oferta", "la promoción", "la compra", "la venta", "la entrega",
    "la mudanza", "la obra", "la reforma", "la casa", "la habitación",
    "la cocina", "la terraza", "la piscina", "la oficina", "la empresa",
    "la tienda", "la farmacia", "la peluquería", "la estación", "la parada",
    "la línea", "la ruta", "la excursión", "la visita", "la quedada", "la cena",
    "la comida", "la fiesta", "la boda", "la celebración", "la sorpresa",
    "la caja", "la mochila", "la maleta", "la lavadora", "la nevera",
    "la radio", "la tele", "la serie", "la película", "la canción",
    "la música", "la guitarra", "la bicicleta", "la moto", "la calle",
    "la avenida", "la plaza", "la playa", "la montaña", "la sierra",
    "la semana", "la fecha", "la hora", "la tarde", "la mañana", "la noche",
    "la semana", "la entrada", "la salida", "la subida", "la bajada",
    "la gala", "la carta", "la receta", "la paella", "la tortilla",
]

OBJETOS_M_PL = [
    "los proyectos", "los informes", "los documentos", "los contratos",
    "los presupuestos", "los artículos", "los correos", "los mensajes",
    "los pedidos", "los paquetes", "los libros", "los cursos", "los exámenes",
    "los trabajos", "los planes", "los viajes", "los coches", "los pisos",
    "los teléfonos", "los ordenadores", "los móviles", "los programas",
    "los archivos", "los códigos", "los servidores", "los discos", "los temas",
    "los debates", "los eventos", "los conciertos", "los partidos", "los menús",
    "los platos", "los regalos", "los juegos", "los ejercicios", "los resúmenes",
    "los capítulos", "los episodios", "los puestos", "los cargos", "los plazos",
    "los trámites", "los permisos", "los billetes", "los vuelos", "los trenes",
    "los autobuses", "los parques", "los restaurantes", "los teatros",
    "los cines", "los museos", "los talleres", "los huertos", "los jardines",
    "los balcones", "los salones", "los baños", "los garajes", "los armarios",
    "los escritorios", "los calendarios", "los horarios", "los precios",
    "los costes", "los gastos", "los alquileres", "los descuentos", "los cupones",
    "los enlaces", "los adjuntos", "los formatos", "los borradores", "los avisos",
    "los mapas", "los planos", "los campos", "los pueblos", "los bares",
    "los festivales", "los chalets",
]

OBJETOS_F_PL = [
    "las aplicaciones", "las tareas", "las reuniones", "las entrevistas",
    "las facturas", "las reservas", "las citas", "las conferencias",
    "las presentaciones", "las clases", "las asignaturas", "las carreras",
    "las becas", "las solicitudes", "las propuestas", "las ideas",
    "las decisiones", "las preguntas", "las respuestas", "las dudas",
    "las noticias", "las fotos", "las imágenes", "las páginas", "las webs",
    "las bases de datos", "las contraseñas", "las cuentas", "las tarjetas",
    "las claves", "las listas", "las copias", "las versiones", "las pruebas",
    "las encuestas", "las estadísticas", "las ofertas", "las promociones",
    "las compras", "las ventas", "las entregas", "las mudanzas", "las obras",
    "las reformas", "las casas", "las habitaciones", "las cocinas",
    "las terrazas", "las piscinas", "las oficinas", "las empresas",
    "las tiendas", "las farmacias", "las estaciones", "las paradas",
    "las líneas", "las rutas", "las excursiones", "las visitas",
    "las quedadas", "las cenas", "las comidas", "las fiestas", "las bodas",
    "las celebraciones", "las sorpresas", "las cajas", "las mochilas",
    "las maletas", "las lavadoras", "las neveras", "las series",
    "las películas", "las canciones", "las bicicletas", "las motos",
    "las calles", "las avenidas", "las plazas", "las playas", "las montañas",
    "las sierras", "las semanas", "las fechas", "las horas", "las tardes",
    "las mañanas", "las noches", "las entradas", "las salidas", "las subidas",
    "las bajadas", "las galas", "las cartas", "las recetas", "las paellas",
]

# ---------------------------------------------------------------------------
# Adjetivos (concordancia) — pares masc/fem
# ---------------------------------------------------------------------------
ADJ_M = [
    "listo", "cansado", "contento", "nervioso", "tranquilo", "aburrido",
    "ocupado", "libre", "rápido", "lento", "fácil", "difícil", "nuevo",
    "viejo", "grande", "pequeño", "bonito", "feo", "caro", "barato",
    "bueno", "malo", "importante", "urgente", "complicado", "sencillo",
    "resuelto", "pendiente", "preparado", "cerrado", "abierto", "limpio",
    "sucio", "lleno", "vacío", "roto", "arreglado", "perfecto", "genial",
    "raro", "curioso", "interesante", "aburrido", "familiar", "conocido",
    "desconocido", "amable", "simpático", "serio", "divertido", "tímido",
    "valiente", "fuerte", "débil", "seguro", "inseguro", "orgulloso",
    "celoso", "enamorado", "soltero", "casado", "joven", "mayor",
]

ADJ_F = [
    "lista", "cansada", "contenta", "nerviosa", "tranquila", "aburrida",
    "ocupada", "libre", "rápida", "lenta", "fácil", "difícil", "nueva",
    "vieja", "grande", "pequeña", "bonita", "fea", "cara", "barata",
    "buena", "mala", "importante", "urgente", "complicada", "sencilla",
    "resuelta", "pendiente", "preparada", "cerrada", "abierta", "limpia",
    "suci­a".replace("­", "a"), "llena", "vacía", "rota", "arreglada",
    "perfecta", "genial", "rara", "curiosa", "interesante", "aburrida",
    "familiar", "conocida", "desconocida", "amable", "simpática", "seria",
    "divertida", "tímida", "valiente", "fuerte", "débil", "segura",
    "insegura", "orgullosa", "celosa", "enamorada", "soltera", "casada",
    "joven", "mayor",
]

# ---------------------------------------------------------------------------
# Expresiones y muletillas del español de España
# ---------------------------------------------------------------------------
MULETILLAS_INICIO = [
    "Oye,", "Mira,", "A ver,", "Pues mira,", "Venga,", "Joder,", "Ostras,",
    "Tía,", "Tío,", "Chico,", "Chica,", "Hombre,", "Mujer,", "Bueno,",
    "Claro,", "Vale,", "Pues,", "Anda,", "Ojalá,", "Ya te digo,",
]

EXPRESIONES_RESPUESTA = [
    "Claro que sí.", "Por supuesto.", "Desde luego.", "Vale, perfecto.",
    "Ya lo creo.", "Sin problema.", "Me parece genial.", "Buena idea.",
    "No te preocupes.", "Tranquilo, tranquila.", "Va a ser que no.",
    "Ni de broma.", "Ni hablar.", "Ya te digo.", "Tela marinera.",
    "Es la caña.", "Mola mucho.", "Qué pasada.", "Qué fuerte.",
    "Vaya tela.", "En fin.", "Bueno, bueno.", "Anda que...",
    "Venga ya.", "No me digas.", "En serio, ¿en serio?",
    "Qué barbaridad.", "Qué cosas.", "Hombre, claro.",
    "Pues claro que sí.", "No sé, no sé.", "A saber.",
    "Depende.", "Ya veremos.", "A lo mejor.", "Puede ser.",
    "Tiene toda la pinta.", "Pinta bien.", "No pinta nada bien.",
    "Se ha liado parda.", "Esto es un lío.", "Qué lío, madre mía.",
    "Estamos apañados.", "Vamos listos.", "¡Qué caos!",
]

# Fórmulas de apertura/cierre de AI-ku (femenino, segunda persona del singular)
AIKU_APERTURAS = [
    "Claro,", "Vale,", "Entendido,", "Muy bien,", "Por supuesto,",
    "Buena pregunta,", "Me alegro de que me lo preguntes,",
    "Déjame pensar,", "Lo tengo,", "Ah, ya veo,",
    "Desde luego,", "Te entiendo,", "Qué interesante,",
    "Vaya, qué curioso,", "Pues mira,",
]

AIKU_CIERRES = [
    "¿Te parece bien?", "¿Qué opinas?", "¿Vale?", "¿Hacemos eso?",
    "¿Te sirve?", "¿Me cuentas más?", "¿Quieres que profundice?",
    "¿Te ha quedado claro?", "¿Seguimos?", "¿Algo más?",
    "Dime si necesitas algo más.", "Avísame si quieres que cambie algo.",
    "Cuéntame cómo te ha ido.", "Ya me contarás.",
]

# Vocativo dirigido a AI-ku (el usuario la trata de tú; femenino)
VOCATIVOS_AIKU = [
    "AI-ku", "Oye, AI-ku", "Mira, AI-ku", "Escucha, AI-ku", "AI-ku, escucha",
    "Venga, AI-ku", "Anda, AI-ku", "Tú, AI-ku", "Oye, tú, AI-ku",
    "AI-ku, vamos a ver", "A ver, AI-ku",
]

# ---------------------------------------------------------------------------
# Parentesco, personas y roles
# ---------------------------------------------------------------------------
FAMILIARES_M = [
    "mi hermano", "mi padre", "mi abuelo", "mi tío", "mi primo", "mi cuñado",
    "mi suegro", "mi sobrino", "mi marido", "mi novio", "mi hijo",
]
FAMILIARES_F = [
    "mi hermana", "mi madre", "mi abuela", "mi tía", "mi prima", "mi cuñada",
    "mi suegra", "mi sobrina", "mi mujer", "mi novia", "mi hija",
]
FAMILIARES_M_PL = [
    "mis hermanos", "mis padres", "mis abuelos", "mis tíos", "mis primos",
    "mis cuñados", "mis suegros", "mis sobrinos", "mis hijos",
]
FAMILIARES_F_PL = [
    "mis hermanas", "mis abuelas", "mis tías", "mis primas", "mis cuñadas",
    "mis suegras", "mis sobrinas", "mis hijas",
]
FAMILIARES_PL = FAMILIARES_M_PL + FAMILIARES_F_PL

AMIGOS_M = ["mi amigo", "mi compañero", "mi vecino", "mi colega", "mi jefe",
            "mi profe", "mi profesor", "mi entrenador", "mi compañero de piso",
            "mi compañero de trabajo", "mi compañero de clase"]
AMIGOS_F = ["mi amiga", "mi compañera", "mi vecina", "mi colega", "mi jefa",
            "mi profe", "mi profesora", "mi entrenadora", "mi compañera de piso",
            "mi compañera de trabajo", "mi compañera de clase"]

# ---------------------------------------------------------------------------
# Tiempos, deícticos
# ---------------------------------------------------------------------------
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
MOMENTOS = ["esta mañana", "esta tarde", "esta noche", "ayer", "anteayer",
            "el otro día", "la semana pasada", "el mes pasado", "el año pasado",
            "hace un rato", "hace un momento", "hace unos días", "hace un par de días",
            "el fin de semana pasado", "el otro fin de semana"]
MOMENTOS_FUT = ["mañana", "pasado mañana", "esta tarde", "esta noche",
                "la semana que viene", "el mes que viene", "el año que viene",
                "el próximo lunes", "el próximo martes", "el próximo miércoles",
                "el próximo jueves", "el próximo viernes", "el próximo sábado",
                "el próximo domingo", "el fin de semana que viene", "dentro de nada",
                "dentro de un rato", "dentro de un par de días", "pronto"]
FRECUENCIA = ["siempre", "casi siempre", "normalmente", "a menudo", "a veces",
              "de vez en cuando", "casi nunca", "nunca", "todos los días",
              "todas las semanas", "cada dos por tres", "de tanto en tanto"]

# ---------------------------------------------------------------------------
# Actividades (infinitivo)
# ---------------------------------------------------------------------------
ACTIVIDADES = [
    "cocinar", "bailar", "cantar", "nadar", "correr", "caminar", "viajar",
    "leer", "escribir", "pintar", "dibujar", "tocar la guitarra", "jugar al tenis",
    "jugar al pádel", "jugar al fútbol", "jugar al baloncesto", "hacer yoga",
    "hacer pilates", "hacer senderismo", "hacer montañismo", "escalar",
    "ir al cine", "ir al teatro", "ir a conciertos", "salir a cenar",
    "salir de copas", "tomar algo", "quedar con los amigos", "visitar museos",
    "coleccionar sellos", "hacer fotografía", "hacer bricolaje", "jardinería",
    "coser", "tejer", "cocinar", "hacer repostería", "aprender idiomas",
    "estudiar historia", "ver series", "jugar a videojuegos", "hacer sudokus",
    "practicar el ajedrez", "montar en bici", "patinar", "hacer surf",
    "hacer vela", "pescar", "ir de compras", "ir al mercadillo", "antojarse",
]

# ---------------------------------------------------------------------------
# Comidas y platos (España)
# ---------------------------------------------------------------------------
COMIDAS_M = ["el cocido", "el cocido madrileño", "el puchero", "el potaje",
             "el gazpacho", "el salmorejo", "el rabo de toro", "el jamón",
             "el queso manchego", "el pulpo a la gallega", "el marisco",
             "el arroz", "el arroz negro", "el arroz a banda", "el caldo",
             "el guiso", "el estofado", "el asado", "el cordero", "el cochinillo",
             "el pan con tomate", "el bocadillo de calamares", "el pincho de tortilla",
             "el churro", "el buñuelo", "el turrón", "el roscón", "el flan",
             "el arroz con leche", "el bizcocho", "el pastel", "el helado"]
COMIDAS_F = ["la paella", "la fideuá", "la tortilla de patatas", "la tortilla española",
             "la fabada", "la lenteja", "la sopa", "la crema de calabaza",
             "la ensalada", "la ensaladilla rusa", "la gamba", "la croqueta",
             "la empanada", "la empanadilla", "la tostada", "la tarta de queso",
             "la tarta de Santiago", "la torrija", "la natilla", "la macedonia",
             "la fruta", "la sandía", "la horchata", "la sangría", "la clara",
             "la cerveza", "la caña", "la tapa", "la ración", "la fideuá"]

# ---------------------------------------------------------------------------
# Establecimientos y sitios
# ---------------------------------------------------------------------------
SITIOS = [
    "el Mercadona", "el Carrefour", "el Lidl", "el Día", "el Hipercor",
    "el Corte Inglés", "el Ikea", "el Leroy Merlin", "el Decathlon",
    "el Zara", "el Mango", "el Mercadona de la esquina", "el supermercado de abajo",
    "el mercado de abastos", "el mercadillo del barrio", "la tienda de la esquina",
    "la panadería", "la pastelería", "la frutería", "la carnicería",
    "la pescadería", "la droguería", "la papelería", "la librería",
    "la farmacia de guardia", "el estanco", "la oficina de correos",
    "el ayuntamiento", "la comisaría", "el juzgado", "la notaría",
    "el ambulatorio", "el centro de salud", "la clínica dental", "la óptica",
    "la peluquería", "la barbería", "el gimnasio del barrio", "la piscina municipal",
    "el polideportivo", "el campo de fútbol", "la pista de pádel",
    "el frontón", "el kiosco de la plaza", "la gasolinera", "el taller mecánico",
    "la ITV", "la estación de tren", "la estación de autobuses", "el aeropuerto",
    "la parada de metro", "la boca de metro", "el apeadero", "la universidad",
    "la facultad", "el instituto", "el colegio", "la guardería", "la biblioteca",
    "el centro cívico", "la asociación de vecinos", "el banco", "el cajero",
    "la oficina de la Seguridad Social", "la oficina de empleo", "la gestoría",
]

# ---------------------------------------------------------------------------
# Tópicos de conversación
# ---------------------------------------------------------------------------
TOPICOS = [
    "el tiempo", "la liga", "el partido de ayer", "las vacaciones",
    "el verano", "el invierno", "el puente", "la Semana Santa", "la Navidad",
    "las rebajas", "el Black Friday", "la cuesta de enero", "la subida de precios",
    "el alquiler", "la hipoteca", "el Euríbor", "la declaración de la renta",
    "el IRPF", "el IVA", "la gasolina", "el diésel", "la DGT", "la ITV",
    "la oposición", "la EVAU", "el máster", "el doctorado", "la beca",
    "el contrato", "la nómina", "la extra", "las prácticas", "el teletrabajo",
    "la oficina", "el jefe", "la empresa", "el despido", "el ERTE",
    "la mudanza", "la reforma", "las obras", "la comunidad de vecinos",
    "el presidente de la comunidad", "la junta", "las derramas", "el ascensor",
    "el wifi", "la fibra", "la cobertura", "la batería", "la factura de la luz",
    "la factura del agua", "la compañía eléctrica", "la compañía de móvil",
    "la portabilidad", "el timo de la estafa", "el phishing", "el correo basura",
    "las redes sociales", "el algoritmo", "la inteligencia artificial",
    "el chatbot", "el asistente virtual", "la aplicación de citas",
    "el grupo de WhatsApp", "la cadena de mensajes", "el meme", "el vídeo viral",
    "la serie de moda", "la película del momento", "el programa de la tele",
    "el reality", "el concurso", "el talent show", "el festival de música",
    "la feria", "las fiestas del pueblo", "la verbena", "los fuegos artificiales",
    "las fallas", "la feria de abril", "los sanfermines", "la tomatina",
    "el encierro", "la procesión", "la romería", "la peregrinación",
    "el camino de Santiago", "el puente de la Constitución", "el finde",
    "el lunes de Pascua", "la mona de Pascua", "los Reyes Magos",
    "el sorteo de Navidad", "el Gordo", "la lotería del Niño", "la primitiva",
    "la quiniela", "el bote", "el premio", "el reintegro", "el décimo",
    "la peña", "el club de fans", "la asociación", "el voluntariado",
    "la ONG", "la protectora de animales", "el refugio", "el perro",
    "el gato", "el hámster", "la tortuga", "el loro", "la pecera",
]

# ---------------------------------------------------------------------------
# Marcadores de respuesta de AI-ku (evitar repetición)
# ---------------------------------------------------------------------------
RESPUESTAS_SI = [
    "Sí, claro.", "Claro que sí.", "Por supuesto.", "Desde luego.",
    "Ya lo creo.", "Vale.", "Vale, vale.", "Perfecto.", "Me parece bien.",
    "Buena idea.", "Sin problema.", "No hay problema.", "Claro que me acuerdo.",
    "Me acuerdo perfectamente.", "Cómo no.", "Evidentemente.", "Naturalmente.",
    "Exacto.", "Exactamente.", "Así es.", "Eso es.", "Tienes razón.",
    "Claro que lo recuerdo.", "Sí, lo recuerdo.", "Sí, me suena.",
    "Ahora me acuerdo.", "Ya me acordaba.", "Sí, sí, ya me acuerdo.",
]

RESPUESTAS_NO = [
    "No, todavía no.", "No, aún no.", "Todavía no.", "Aún no.",
    "No, la verdad es que no.", "Pues no.", "No, no me suena.",
    "No lo sé.", "No tengo ni idea.", "Ni idea.", "No me acuerdo.",
    "Ya no me acuerdo.", "No lo recuerdo.", "Lo siento, no lo recuerdo.",
    "La verdad, no.", "Pues mira, no.", "No, no lo creo.",
    "No, no me lo habías dicho.", "No, es la primera vez que me lo cuentas.",
    "No, no me habías contado nada.", "No, no lo habíamos hablado.",
]
