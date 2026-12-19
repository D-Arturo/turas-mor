"""Genera index.html para el viaje a Escocia (enero 2027).

Uso: python3 build.py  ->  escribe index.html en esta carpeta.
Para cambiar el itinerario, edita los datos de DAYS / CHECKLIST / TIPS / SOURCES y vuelve a ejecutar.
"""
from html import escape
from urllib.parse import quote_plus

UPDATED = "19 de diciembre de 2026"


def gmaps(query):
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(query)


# Cada parada: (hora, nº en el mapa o None, nombre, descripción, por qué parar, notas, búsqueda en Google Maps o None)
DAYS = [
    {
        "id": "d15", "color": "d15", "date": "Viernes 15", "route": "Edimburgo → Glencoe → Fort William",
        "night": "Fort William", "drive": "~3 h 20", "light": "de 8:45 a 16:15",
        "intro": "Ruta por los Trossachs y la A82 por Rannoch Moor, la entrada más espectacular a Glencoe.",
        "stops": [
            ("8:00", None, "Salida del aeropuerto", "Recogida del coche y salida hacia el oeste por la M9.",
             "Saliendo antes del amanecer se llega a los Kelpies con la primera luz.", "Aún de noche; tramo de autopista", None),
            ("8:30–9:15", "1", "The Kelpies (Falkirk)", "Dos cabezas de caballo de acero de 30 m junto al canal, homenaje a los caballos que tiraban de las barcazas.",
             "Son de las mayores esculturas de caballos del mundo y, al amanecer, con el cielo detrás, dan una de las mejores fotos del viaje.", "30 min desde el aeropuerto; acceso libre", "The Kelpies, Falkirk"),
            ("10:15–10:45", "2", "Loch Lubnaig y Falls of Leny", "Lago estrecho entre montañas boscosas y rápidos junto a la carretera, ya dentro del parque nacional de Loch Lomond y los Trossachs.",
             "Es el primer paisaje de Highlands del día y está en la misma carretera, sin desvíos.", "Paradas cortas pasado Callander", "Falls of Leny, Callander"),
            ("11:00–11:30", "3", "Falls of Dochart (Killin)", "Rápidos que forma el río Dochart en mitad del pueblo, vistos desde un puente de piedra.",
             "Es una cascada que se ve sin caminar y en invierno baja con mucha agua.", "Desvío de ~10 min", "Falls of Dochart, Killin"),
            ("12:00–12:45", "4", "Tyndrum", "Pueblo pequeño en el cruce de las carreteras hacia Glencoe y Oban.",
             "Es el último lugar cómodo para comer y repostar antes de Glencoe.", "Comida y gasolina", "Tyndrum"),
            ("13:00–13:30", "5", "Loch Tulla y Rannoch Moor", "Lago con pinos al pie de las montañas del Black Mount y, después, una meseta de turberas y lagunas sin árboles.",
             "Es uno de los paisajes más salvajes de Gran Bretaña y se ve desde la propia carretera.", "Miradores junto a la A82", "Loch Tulla Viewpoint"),
            ("13:45–14:15", "6", "Buachaille Etive Mòr", "Montaña en forma de pirámide (1.022 m) que vigila la entrada a Glen Coe, con una casa blanca solitaria al pie.",
             "Es la imagen más famosa de Glencoe, y con nieve impresiona aún más.", "Aparcamiento junto a la A82", "Buachaille Etive Mor, Glencoe"),
            ("14:30–15:00", None, "Three Sisters", "Tres crestas paralelas que caen sobre el fondo del valle de Glen Coe.",
             "Desde este mirador se entiende la escala del valle: es la vista clásica de Glencoe.", "Aparcamiento grande junto a la A82", "Three Sisters Viewpoint, Glencoe"),
            ("15:15–15:50", "7", "Pueblo de Glencoe y Loch Leven", "Casas junto al lago donde el valle se abre hacia el mar; aquí ocurrió la masacre de Glencoe de 1692.",
             "Cierra la visita al valle con su historia y con la luz baja de la tarde sobre el agua.", "Miradores junto al lago, en coche", "Glencoe village"),
            ("16:15", None, "Old Inverlochy Castle (Fort William)", "Ruinas de un castillo cuadrado del siglo XIII con torres en las esquinas, junto al río Lochy y con el Ben Nevis detrás.",
             "Está de camino al alojamiento y a la puesta de sol tiene muy buena luz.", "Solo por fuera: el interior está cerrado mientras inspeccionan los muros. 25 min desde Glencoe", "Old Inverlochy Castle, Fort William"),
        ],
        "after": "El centro de visitantes de Glencoe tiene horario de invierno reducido: si os interesa, confirmadlo antes; lo esencial es el paisaje.",
    },
    {
        "id": "d16", "color": "d16", "date": "Sábado 16", "route": "Fort William → Glenfinnan → Lago Ness → Inverness",
        "night": "Inverness", "drive": "~2 h 45", "light": "de 8:45 a 16:07",
        "intro": "Glenfinnan al amanecer, después el Gran Glen por la A82 y llegada a Inverness con casi dos horas de luz para ver la ciudad.",
        "stops": [
            ("8:00", None, "Neptune's Staircase (Banavie)", "Escalera de 8 esclusas del Canal de Caledonia, obra de Thomas Telford, con el Ben Nevis al fondo.",
             "Está a 5 min, en la carretera a Glenfinnan, y aprovecha las primeras luces.", "Parada rápida si ya hay luz", "Neptune's Staircase, Banavie"),
            ("8:40–10:00", "1", "Glenfinnan", "El viaducto curvo de 21 arcos (1901) por el que pasa el tren de Harry Potter, y el monumento junto al Loch Shiel donde Bonnie Prince Charlie inició la rebelión jacobita de 1745.",
             "Reúne paisaje, historia jacobita y uno de los escenarios de cine más conocidos de Escocia.", "Mirador del viaducto a pocos minutos del centro de visitantes, que abre a las 9:30. Los trenes de ScotRail cruzan el viaducto aunque no haya tren de vapor", "Glenfinnan Visitor Centre"),
            ("10:45–10:55", "2", "Commando Memorial (Spean Bridge)", "Grupo escultórico de 1952 en honor a los comandos británicos que se entrenaron en esta zona en la Segunda Guerra Mundial.",
             "Es uno de los mejores miradores sobre el Ben Nevis y está junto a la carretera.", "Parada breve", "Commando Memorial, Spean Bridge"),
            ("11:30–11:50", "3", "Fort Augustus", "Pueblo en el extremo sur del Lago Ness, atravesado por una escalera de esclusas del canal.",
             "Es la primera vista del Lago Ness; con 20 minutos basta para ver las esclusas.", "Parada corta, sin comida", "Fort Augustus Locks"),
            ("12:25–13:45", "4", "Castillo de Urquhart", "Ruinas de una fortaleza medieval sobre un promontorio del Lago Ness, con la torre Grant y un trabuquete reconstruido.",
             "Es la postal del Lago Ness y uno de los castillos más visitados de Escocia; en invierno hay mucha menos gente.", "Invierno: 9:30–16:30. <strong>Reservad entrada y aparcamiento online.</strong> Comida en el café del castillo (confirmad su horario)", "Urquhart Castle"),
            ("14:15–16:10", None, "Inverness con luz", "Paseo por la orilla del río Ness hasta las Ness Islands, la catedral de St Andrew y la explanada del castillo, con vistas sobre la ciudad y el río.",
             "Es la parte de la ciudad que se pierde de noche: el río y las vistas desde el castillo.", "Paseo urbano y llano junto al río. Anochece hacia las 16:07", "Ness Islands, Inverness"),
            ("Desde 16:10", None, "Inverness Castle Experience, Victorian Market y pubs", "El castillo convertido en museo sobre las Highlands, el mercado victoriano cubierto y pubs con música tradicional.",
             "Son visitas bajo techo que aprovechan la tarde sin luz.", "El castillo abrió como museo en febrero de 2026; <strong>confirmad horario de invierno y reservad</strong>", "Inverness Castle Experience"),
        ],
        "after": "Alternativa a Urquhart: crucero por el Lago Ness con Jacobite Cruises, que opera todo el año desde Dochgarroch o Clansman Harbour (algunas opciones incluyen la visita al castillo).",
    },
    {
        "id": "d17", "color": "d17", "date": "Domingo 17", "route": "Inverness → Cairngorms → Edimburgo",
        "night": "Edimburgo", "drive": "~4 h 15 (A) o ~4 h (B)", "light": "de 8:47 a 16:15",
        "intro": "Dos opciones con la misma mañana: Clava Cairns y Loch Morlich, en los Cairngorms. La A sigue por los lagos de Perthshire (Queen's View y Pitlochry) hasta Dunkeld. La B va directa a Dunkeld para llegar a tiempo al Wallace Monument de Stirling.",
        "options": [
            {"key": "A", "color": "d17", "title": "Opción A: lagos de los Cairngorms y Perthshire", "stops": [
                ("8:30–9:00", "1", "Clava Cairns", "Necrópolis de la Edad de Bronce con túmulos de piedra y círculos de menhires entre árboles.",
                 "Tiene unos 4.000 años, está a 15 min de Inverness y es una visita corta muy distinta al resto del viaje.", "Acceso libre", "Clava Cairns"),
                ("9:55–10:40", "2", "Loch Morlich (Glenmore)", "Lago rodeado de pinar caledoniano, con una playa de arena a los pies de las montañas Cairngorm, a 15 min de Aviemore por la carretera de la estación de esquí.",
                 "Es la vista más alpina del viaje: playa, bosque y cumbres que en enero suelen estar nevadas, todo desde el aparcamiento.", "~55 min desde Clava. Aparcamientos de pago junto a la playa; el principal estuvo en obras hasta abril de 2026, confirmad cuál está abierto", "Loch Morlich Beach"),
                ("12:00–12:30", "3", "Queen's View (Loch Tummel)", "Mirador sobre el Loch Tummel con la montaña cónica de Schiehallion (1.083 m) al fondo.",
                 "Es la vista más famosa de Highland Perthshire y se llega por un camino corto y llano.", "~1 h 20 desde Loch Morlich. 5 min a pie desde el aparcamiento (de pago); café y aseos cerrados en invierno", "Queen's View, Pitlochry"),
                ("12:45–13:45", "4", "Pitlochry: presa y comida", "Presa hidroeléctrica de 1951 que forma el Loch Faskally, con una escala para salmones junto al río.",
                 "Es la parada para comer, y la presa se ve desde fuera, a pocos minutos del centro; tras lluvias fuertes el agua rebosa el muro.", "En enero no suben salmones. Centro de visitantes: 5 días por semana en invierno", "Pitlochry Dam"),
                ("14:05–15:00", "5", "Catedral de Dunkeld", "Catedral medieval junto al río Tay: la nave está en ruinas y el coro sigue siendo iglesia parroquial.",
                 "Es una parada tranquila a la orilla del río que parte el último tramo de coche.", "Invierno 10:00–16:00, última entrada 15:30", "Dunkeld Cathedral"),
                ("16:15", None, "Devolución del coche en el aeropuerto", "",
                 "Termina la parte en coche.", "~1 h 15 desde Dunkeld; tranvía al centro", "Edinburgh Airport"),
            ]},
            {"key": "B", "color": "d17b", "title": "Opción B: Wallace Monument (Stirling)", "stops": [
                ("8:30–9:00", "1", "Clava Cairns", "Igual que en la opción A.", "", "Acceso libre", "Clava Cairns"),
                ("9:55–10:40", "2", "Loch Morlich (Glenmore)", "Igual que en la opción A.", "", "Aparcamiento de pago", "Loch Morlich Beach"),
                ("10:40–12:00", None, "A9 hacia el sur", "Carretera que cruza los Cairngorms y baja por el valle del Tay.",
                 "Saltarse Queen's View y Pitlochry deja tiempo para Stirling.", "~1 h 20 hasta Dunkeld", None),
                ("12:00–12:45", "5", "Catedral de Dunkeld", "Igual que en la opción A.", "", "Invierno 10:00–16:00", "Dunkeld Cathedral"),
                ("12:45–13:15", None, "Comida rápida en Dunkeld", "Pueblo pequeño con cafés junto a la catedral.",
                 "Es el último sitio cómodo para comer antes de Stirling.", "Sin reserva", None),
                ("14:05–15:20", "B", "National Wallace Monument", "Torre victoriana de 67 m sobre la colina de Abbey Craig, con la espada atribuida a William Wallace y 246 escalones hasta el mirador.",
                 "Desde arriba se ven el castillo de Stirling y el lugar de la batalla del puente de Stirling (1297), donde Wallace venció a los ingleses.", "~50 min desde Dunkeld. <strong>Entrad antes de las 15:00</strong> (última entrada 1 h antes del cierre). Confirmad horario de invierno y los 2 días de cierre de enero", "National Wallace Monument"),
                ("16:15", None, "Devolución del coche en el aeropuerto", "", "Termina la parte en coche.", "~45 min por la M9; tranvía al centro", "Edinburgh Airport"),
            ]},
        ],
        "after": "Noche: cena y paseo por el Old Town iluminado.",
    },
    {
        "id": "d18", "color": "d18", "date": "Lunes 18", "route": "Edimburgo a pie",
        "night": "Edimburgo", "drive": "sin coche", "light": "de 8:35 a 16:15",
        "intro": "Luz para lo de fuera; museos y visitas guiadas para después de las 17:00.",
        "stops": [
            ("8:00–9:15", None, "Calton Hill", "Colina en pleno centro con el National Monument, una réplica inacabada del Partenón, y el Nelson Monument.",
             "Es la vista clásica de Edimburgo: castillo, Old Town y Arthur's Seat de un vistazo, con la luz del amanecer.", "Escaleras de 5 min desde Princes Street", "Calton Hill, Edinburgh"),
            ("9:30–11:30", None, "Holyrood y Royal Mile", "El palacio de Holyroodhouse, residencia oficial de la monarquía en Escocia, y la calle que sube hasta el castillo, con sus callejones (closes) y la catedral de St Giles.",
             "Es el eje del Old Town: en una mañana se recorre la historia de la ciudad de punta a punta.", "El palacio puede cerrar por actos oficiales; consultad antes", "Palace of Holyroodhouse"),
            ("11:45–12:45", None, "Dean Village y Water of Leith", "Antiguo barrio de molinos junto al río, a pocos minutos de Princes Street.",
             "Muestra una cara tranquila y casi de pueblo de la ciudad, muy distinta del Old Town.", "Paseo urbano de unos 20 min desde el Old Town", "Dean Village, Edinburgh"),
            ("13:00–14:00", None, "Grassmarket y Victoria Street", "Antigua plaza de mercado bajo el castillo y la calle curva de fachadas de colores que sube hacia la Royal Mile.",
             "Es la mejor zona para comer cerca del castillo, y Victoria Street es de las calles más fotografiadas de la ciudad.", "Comida; Greyfriars Kirkyard al lado", "Victoria Street, Edinburgh"),
            ("14:15–16:30", None, "Castillo de Edimburgo", "Fortaleza sobre una roca volcánica con las joyas de la corona escocesa (Honours of Scotland), la capilla de St Margaret y las murallas sobre la ciudad.",
             "Es el monumento más importante de Escocia y, a esta hora, se ve la puesta de sol desde las murallas.", "Invierno: 9:30–17:00, última entrada 16:00. <strong>Reservad hora</strong>", "Edinburgh Castle"),
            ("16:30–17:00", None, "Princes Street Gardens", "Jardines en el antiguo lago que había bajo el castillo.",
             "Desde abajo se ve el castillo iluminado al anochecer.", "Acceso libre", "Princes Street Gardens"),
            ("Desde 17:00", None, "National Museum of Scotland, Real Mary King's Close o un tour de fantasmas", "Museo gratuito de historia escocesa, o callejones del siglo XVII enterrados bajo la Royal Mile.",
             "Llenan las horas sin luz con visitas a cubierto.", "Confirmad horarios de tarde", "The Real Mary King's Close"),
        ],
    },
]

CHECKLIST = [
    ("urquhart", "Reservar entrada y aparcamiento del castillo de Urquhart", "día 16"),
    ("urquhart-cafe", "Confirmar el horario de invierno del café de Urquhart", "día 16"),
    ("inverness-castle", "Reservar el Inverness Castle Experience y confirmar su horario de invierno", "día 16"),
    ("morlich", "Confirmar qué aparcamiento de Loch Morlich está abierto", "día 17"),
    ("wallace", "Opción B: confirmar el horario del Wallace Monument y que no cierre por mantenimiento", "día 17"),
    ("edinburgh-castle", "Reservar hora en el castillo de Edimburgo, hacia las 14:15", "día 18"),
    ("tram", "Comprobar el primer tranvía al aeropuerto o reservar taxi", "día 19"),
]

TIPS = [
    ("Carreteras", "En enero puede haber nieve o hielo en Rannoch Moor (A82) y en el puerto de Drumochter (A9). Mirad Traffic Scotland y el parte del tiempo cada mañana. Se conduce por la izquierda."),
    ("Comidas", "En invierno muchos cafés rurales cierran pronto o algunos días. Llevad algo de picar en el coche."),
    ("Coche", "Recogida en el aeropuerto el 15 a primera hora; devolución el domingo 17 por la tarde en el aeropuerto, que es la opción más sencilla en domingo."),
    ("Vuelo del 19", "Si sale muy temprano, comprobad el primer tranvía al aeropuerto o reservad taxi (25–30 min desde el centro)."),
    ("Ropa", "Máximas de unos 6 °C y lluvia frecuente. Impermeable y calzado con buena suela para suelos mojados."),
    ("Sin cobertura", "En tramos como Rannoch Moor o Glencoe el móvil puede quedarse sin datos. Descargad el mapa de la zona en Google Maps antes de salir."),
]

SOURCES = [
    ("Horario de Urquhart Castle (Historic Environment Scotland)", "https://www.historicenvironment.scot/visit-a-place/places/urquhart-castle/access/"),
    ("Glenfinnan: planificar la visita (NTS)", "https://www.nts.org.uk/visit/places/glenfinnan-monument/planning-your-visit"),
    ("Horario del castillo de Edimburgo", "https://edinburghcastle.scot/visit/opening-hours"),
    ("The Jacobite, temporada 2027 (West Coast Railways)", "https://westcoastrailways.co.uk"),
    ("Cruceros por el Lago Ness (Jacobite Cruises)", "https://jacobite.co.uk/tours/contemplation"),
    ("National Wallace Monument: preguntas frecuentes", "https://www.nationalwallacemonument.com/plan-your-visit/faqs/"),
    ("Catedral de Dunkeld: horario de invierno (HES)", "https://historicenvironment.scot/about-us/news/dunkeld-cathedral-grounds-reopen-to-the-public"),
    ("Old Inverlochy Castle: acceso (Parks & Gardens UK)", "https://www.parksandgardens.org/places/old-inverlochy-castle"),
    ("Inverness Castle Experience: apertura (VisitScotland)", "https://www.visitscotland.org/news/inverness-castle-experience"),
    ("Queen's View: acceso", "https://sobt.co.uk/?p=246"),
    ("Loch Morlich Beach (Forestry and Land Scotland)", "https://forestryandland.gov.scot/loch-morlich-beach"),
    ("Presa y escala de salmones de Pitlochry", "https://pitlochry-scotland.co.uk/local-walks/pitlochry-dam-and-fish-ladder-walk.php"),
    ("Orto y ocaso en Fort William en enero (weather2travel)", "https://weather2travel.com/scotland/fort-william/january/?Units=1"),
    ("Orto y ocaso en Inverness en enero (whereandwhen)", "https://www.whereandwhen.net/when/europe/united-kingdom/inverness/month/january/"),
]

# ---------------------------------------------------------------- mapa

def P(la, lo):
    return (60 + (lo + 5.55) * 209, 170 + (57.55 - la) * 380)

pts = {k: P(*v) for k, v in {
    "air": (55.95, -3.37), "kel": (56.02, -3.75), "lub": (56.29, -4.25), "kil": (56.47, -4.32), "tyn": (56.44, -4.71),
    "tul": (56.52, -4.77), "bua": (56.65, -4.90), "gco": (56.68, -5.10), "fw": (56.82, -5.11), "gfn": (56.87, -5.44),
    "com": (56.90, -4.93), "fa": (57.14, -4.68), "urq": (57.32, -4.44), "inv": (57.48, -4.22), "cla": (57.47, -4.07),
    "avi": (57.19, -3.83), "mor": (57.167, -3.70), "qv": (56.716, -3.857), "pit": (56.70, -3.73), "dun": (56.56, -3.59),
    "per": (56.40, -3.43), "stg": (56.14, -3.92), "edi": (55.95, -3.19), "ben": (56.797, -5.004),
}.items()}

FORTH = [(56.11, -3.79), (56.07, -3.72), (56.03, -3.70), (56.02, -3.60), (55.99, -3.40), (55.98, -3.30), (55.98, -3.17), (55.95, -3.05), (56.01, -2.86), (56.06, -2.72), (56.00, -2.52), (55.85, -2.30), (55.70, -1.80), (57.20, -1.80), (56.96, -2.21), (56.71, -2.47), (56.56, -2.58), (56.50, -2.71), (56.47, -2.87), (56.46, -2.97), (56.45, -3.06), (56.40, -3.30), (56.39, -3.42), (56.37, -3.35), (56.35, -3.24), (56.41, -3.05), (56.44, -2.88), (56.40, -2.80), (56.34, -2.79), (56.28, -2.58), (56.19, -2.82), (56.19, -3.00), (56.11, -3.16), (56.06, -3.23), (56.05, -3.30), (56.03, -3.43), (56.06, -3.63), (56.08, -3.72), (56.12, -3.80)]
MORAY = [(57.48, -4.45), (57.47, -4.30), (57.475, -4.22), (57.53, -4.10), (57.58, -4.00), (57.59, -3.87), (57.65, -3.65), (57.70, -3.49), (57.72, -3.28), (57.78, -2.90), (57.95, -2.90), (57.95, -4.05), (57.68, -4.03), (57.58, -4.13), (57.50, -4.24), (57.495, -4.45)]
LINNHE = [(56.83, -5.10), (56.80, -5.13), (56.71, -5.22), (56.68, -5.20), (56.62, -5.32), (56.55, -5.38), (56.45, -5.45), (56.41, -5.48), (56.30, -5.62), (56.00, -5.70), (55.70, -5.75), (55.70, -6.20), (57.10, -6.20), (57.00, -5.85), (56.52, -5.62), (56.52, -5.58), (56.60, -5.48), (56.62, -5.42), (56.72, -5.25), (56.80, -5.15), (56.835, -5.12)]
LOCHS = [((57.15, -4.68), (57.44, -4.30), 9), ((56.28, -4.70), (56.03, -4.58), 7), ((56.712, -3.87), (56.69, -4.12), 7), ((57.168, -3.735), (57.163, -3.675), 7)]


def f(v):
    return f"{v:.1f}"


def path(keys):
    return "".join(("L" if i else "M") + f(pts[k][0]) + " " + f(pts[k][1]) for i, k in enumerate(keys))


def poly(coords):
    return " ".join(f"{f(x)},{f(y)}" for x, y in (P(*c) for c in coords))


def marker(key, num, cls):
    x, y = pts[key]
    return (f'<g class="mk {cls}"><circle cx="{f(x)}" cy="{f(y)}" r="10"/>'
            f'<text x="{f(x)}" y="{f(y + 3.8)}">{num}</text></g>')


def night(key):
    x, y = pts[key]
    return f'<circle class="night" cx="{f(x)}" cy="{f(y)}" r="11"/>'


def tower(x, y):
    return f'<path class="tower" d="M{f(x - 6)} {f(y + 5)}v-8h2.4v2h2.4v-2h2.4v2h2.4v-2h2.4v8z"/>'


def label(x, y, text, cls="", anchor="start"):
    return f'<text class="lb {cls}" x="{x}" y="{y}" text-anchor="{anchor}">{escape(text)}</text>'


def build_map():
    s = []
    s.append('<svg class="map" viewBox="8 66 744 786" role="img" aria-label="Mapa de la ruta: tres días de coche por las Highlands y un día a pie en Edimburgo">')
    s.append('<defs><clipPath id="clip"><rect x="8" y="66" width="744" height="786" rx="12"/></clipPath></defs>')
    s.append('<g clip-path="url(#clip)"><rect x="8" y="66" width="744" height="786" class="land"/>')
    s.append(f'<g class="sea"><polygon points="{poly(FORTH)}"/><polygon points="{poly(MORAY)}"/><polygon points="{poly(LINNHE)}"/></g>')
    for a, b, w in LOCHS:
        (x1, y1), (x2, y2) = P(*a), P(*b)
        s.append(f'<line class="loch" x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke-width="{w}"/>')
    s += [label(744, 712, "Mar del Norte", "geo", "end"), label(298, 306, "Lago Ness", "geo"), label(244, 716, "Loch Lomond", "geo", "end"), label(470, 392, "Cairngorms", "geo")]
    bx, by = pts["ben"]
    s.append(f'<path class="peak" d="M{f(bx)} {f(by - 7)}l6 10h-12z"/>' + label(f(bx + 10), f(by + 4), "Ben Nevis", "geo-s"))
    s.append(f'<path class="tram" d="{path(["air", "edi"])}"/>')
    s.append(f'<g class="route d15"><path d="{path(["air", "kel", "lub", "kil", "tyn", "tul", "bua", "gco", "fw"])}"/></g>')
    s.append(f'<g class="route d16"><path class="dash" d="{path(["fw", "gfn"])}"/><path d="{path(["fw", "com", "fa", "urq", "inv"])}"/></g>')
    s.append(f'<g class="route d17"><path class="dash" d="{path(["avi", "mor"])}"/><path d="{path(["inv", "cla", "avi", "qv", "pit", "dun", "per", "air"])}"/></g>')
    s.append(f'<g class="route d17b"><path d="{path(["per", "stg", "air"])}"/></g>')
    for k in ("avi", "per"):
        x, y = pts[k]
        s.append(f'<circle class="pass" cx="{f(x)}" cy="{f(y)}" r="3.5"/>')
    s += [night(k) for k in ("air", "fw", "inv", "edi")]
    s += [tower(pts["fw"][0], pts["fw"][1] - 1), tower(pts["edi"][0], pts["edi"][1] - 1), tower(270, 257)]
    for i, k in enumerate(["kel", "lub", "kil", "tyn", "tul", "bua", "gco"], 1):
        s.append(marker(k, i, "d15"))
    for i, k in enumerate(["gfn", "com", "fa", "urq"], 1):
        s.append(marker(k, i, "d16"))
    for i, k in enumerate(["cla", "mor", "qv", "pit", "dun"], 1):
        s.append(marker(k, i, "d17"))
    s.append(marker("stg", "B", "d17b"))
    L = [
        (83, 410, "Glenfinnan", "", "middle"), (136, 472, "Fort William", "strong", "end"), (136, 487, "noche 15", "s", "end"),
        (136, 501, "y Old Inverlochy", "s", "end"), (140, 524, "Glencoe", "", "end"), (212, 522, "Buachaille Etive Mòr", "", "start"),
        (209, 566, "Loch Tulla y Rannoch Moor", "", "end"), (222, 608, "Tyndrum", "", "end"), (339, 603, "Falls of Dochart", "", "start"),
        (348, 659, "Loch Lubnaig", "", "start"), (388, 731, "Wallace Monument", "", "end"), (422, 762, "The Kelpies", "", "end"),
        (504, 810, "Aeropuerto", "strong", "end"), (504, 825, "noche 14, recogida del coche", "s", "end"),
        (566, 806, "Edimburgo", "strong", "start"), (566, 822, "noches 17 y 18, castillo", "s", "start"), (566, 837, "día 18 a pie", "s", "start"),
        (204, 421, "Commando Memorial", "", "start"), (228, 331, "Fort Augustus", "", "end"), (260, 262, "Castillo de Urquhart", "", "end"),
        (320, 184, "Inverness", "strong", "end"), (320, 199, "noche 16", "s", "end"), (384, 205, "Clava Cairns", "", "start"),
        (424, 296, "Aviemore", "s", "start"), (460, 320, "Loch Morlich", "", "start"), (402, 474, "Queen's View", "", "end"),
        (454, 498, "Pitlochry", "", "start"), (486, 534, "Catedral de Dunkeld", "", "start"), (513, 598, "Perth", "s", "start"),
    ]
    s += [label(x, y, t, c, a) for x, y, t, c, a in L]
    s.append('</g><rect x="8" y="66" width="744" height="786" rx="12" class="frame"/></svg>')
    return "\n".join(s)


# ---------------------------------------------------------------- html

def stop_html(stop, cls):
    time, num, name, desc, why, notes, q = stop
    badge = f'<span class="num {cls}">{num}</span>' if num else '<span class="num none" aria-hidden="true"></span>'
    parts = [f'<li class="stop">', f'<div class="when">{escape(time)}</div>', badge, '<div class="body">',
             f'<h4>{escape(name)}</h4>']
    if desc:
        parts.append(f'<p class="desc">{escape(desc)}</p>')
    if why:
        parts.append(f'<p class="why"><span>Por qué parar:</span> {escape(why)}</p>')
    if notes:
        parts.append(f'<p class="notes">{notes}</p>')  # puede llevar <strong>
    if q:
        parts.append(f'<a class="go" href="{gmaps(q)}" target="_blank" rel="noopener">Abrir en Google Maps</a>')
    parts.append('</div></li>')
    return "".join(parts)


# Inicio y final de cada recorrido (búsqueda en Google Maps, etiqueta corta) y modo de viaje.
ROUTE_ENDS = {
    "d15": (("Edinburgh Airport", "Aeropuerto"), ("Fort William", "Fort William"), "driving"),
    "d16": (("Fort William", "Fort William"), None, "driving"),
    "A": (("Inverness", "Inverness"), None, "driving"),
    "B": (("Inverness", "Inverness"), None, "driving"),
    "d18": (None, None, "walking"),
}

SHORT = {"Devolución del coche en el aeropuerto": "Aeropuerto", "Inverness Castle Experience, Victorian Market y pubs": "castillo de Inverness",
         "National Museum of Scotland, Real Mary King's Close o un tour de fantasmas": "Mary King's Close"}


def short(name):
    return SHORT.get(name, name.split(" (")[0].split(":")[0].split(" y ")[0])


def legs(key, stops):
    """Divide el recorrido en tramos con, como mucho, 3 paradas intermedias (límite de Google Maps en el móvil)."""
    start, end, mode = ROUTE_ENDS[key]
    pts = ([start] if start else []) + [(s[6], short(s[2])) for s in stops if s[6]] + ([end] if end else [])
    dedup = [p for i, p in enumerate(pts) if i == 0 or p[0] != pts[i - 1][0]]
    out, i = [], 0
    while i < len(dedup) - 1:
        j = min(i + 4, len(dedup) - 1)
        seg = dedup[i:j + 1]
        url = ("https://www.google.com/maps/dir/?api=1&travelmode=" + mode + "&origin=" + quote_plus(seg[0][0]) +
               "&destination=" + quote_plus(seg[-1][0]))
        if len(seg) > 2:
            url += "&waypoints=" + quote_plus("|".join(p[0] for p in seg[1:-1]))
        out.append((url, seg[0][1], seg[-1][1], len(seg) - 2))
        i = j
    return out


def legs_html(key, stops, cls):
    ls = legs(key, stops)
    verb = "a pie" if ROUTE_ENDS[key][2] == "walking" else "en coche"
    items = "".join(
        f'<li><a class="leg" href="{escape(u)}" target="_blank" rel="noopener"><span class="leg-n">Tramo {n}</span> {escape(a)} → {escape(b)}'
        f'<span class="leg-s">{k} parada{"s" if k != 1 else ""} intermedia{"s" if k != 1 else ""}</span></a></li>'
        for n, (u, a, b, k) in enumerate(ls, 1))
    return (f'<div class="legs {cls}"><p class="legs-t">Ruta {verb} en Google Maps, por tramos</p><ul>{items}</ul></div>')


def day_html(d):
    out = [f'<section class="day {d["color"]}" id="{d["id"]}">',
           f'<header class="dayhead"><h2>{escape(d["date"])}</h2><p class="route">{escape(d["route"])}</p>',
           '<dl class="facts">',
           f'<div><dt>Noche</dt><dd>{escape(d["night"])}</dd></div>',
           f'<div><dt>Coche</dt><dd>{escape(d["drive"])}</dd></div>',
           f'<div><dt>Luz</dt><dd>{escape(d["light"])}</dd></div>',
           '</dl></header>', f'<p class="intro">{escape(d["intro"])}</p>']
    if "options" in d:
        for i, o in enumerate(d["options"]):
            out.append(f'<details class="option {o["color"]}"{" open" if i == 0 else ""}><summary>{escape(o["title"])}</summary>')
            out.append(legs_html(o["key"], o["stops"], o["color"]))
            out.append('<ol class="stops">' + "".join(stop_html(s, o["color"]) for s in o["stops"]) + '</ol></details>')
    else:
        out.append(legs_html(d["id"], d["stops"], d["color"]))
        out.append('<ol class="stops">' + "".join(stop_html(s, d["color"]) for s in d["stops"]) + '</ol>')
    if d.get("after"):
        out.append(f'<p class="after">{escape(d["after"])}</p>')
    out.append('</section>')
    return "\n".join(out)


CSS = """
:root{--paper:#f5f7f6;--card:#ffffff;--ink:#16202b;--muted:#566370;--rule:#dfe5e8;--sea:#d4e5ef;--sea-line:#9fbfd3;--land:#ffffff;
--d15:#2f6fc9;--d16:#d0602b;--d17:#1c946a;--d17b:#c4457c;--d18:#a8790a;--tint-d15:#e3edfb;--tint-d16:#fbe9df;--tint-d17:#ddf2e8;--tint-d17b:#f9e1eb;--tint-d18:#f6edd3}
@media (prefers-color-scheme:dark){:root{--paper:#11171d;--card:#18212a;--ink:#e8edf1;--muted:#9fadba;--rule:#2a3540;--sea:#1d3446;--sea-line:#35556c;--land:#141c23;
--d15:#6c9ff0;--d16:#ef8a57;--d17:#4cc596;--d17b:#ea7aa9;--d18:#d9ac3f;--tint-d15:#1d2d45;--tint-d16:#3a271c;--tint-d17:#17342a;--tint-d17b:#3a1f2c;--tint-d18:#352b12}}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:64px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.55 "Atkinson Hyperlegible",system-ui,sans-serif}
h1,h2,h3,h4{font-family:Literata,Georgia,serif;line-height:1.2;margin:0}
a{color:inherit}
.wrap{max-width:860px;margin:0 auto;padding:0 18px}
.top{padding-top:40px;padding-bottom:20px}
.top h1{font-size:clamp(44px,9vw,76px);font-weight:600;letter-spacing:-.01em}
.top .sub{font-size:20px;margin:8px 0 4px}
.top .gloss{color:var(--muted);margin:0}
nav.days{position:sticky;top:0;z-index:5;background:var(--paper);border-bottom:1px solid var(--rule)}
nav.days .wrap{display:flex;gap:6px;overflow-x:auto;padding-top:10px;padding-bottom:10px}
nav.days a{flex:none;text-decoration:none;padding:6px 12px;border-radius:999px;border:1.5px solid var(--rule);font-size:15px;white-space:nowrap}
nav.days a.d15{border-color:var(--d15)}nav.days a.d16{border-color:var(--d16)}nav.days a.d17{border-color:var(--d17)}nav.days a.d18{border-color:var(--d18)}
nav.days a:focus-visible,.go:focus-visible,summary:focus-visible,.check input:focus-visible{outline:3px solid var(--d15);outline-offset:2px}
section{padding:28px 0}
section>h2{font-size:28px;margin-bottom:12px}
.map{width:100%;height:auto;display:block}
.land{fill:var(--land)}.frame{fill:none;stroke:var(--rule)}
.sea polygon{fill:var(--sea);stroke:var(--sea-line);stroke-width:1;stroke-linejoin:round}
.loch{stroke:var(--sea);stroke-linecap:round}
.route path{fill:none;stroke-width:3.5;stroke-linejoin:round;stroke-linecap:round}.route .dash{stroke-dasharray:6 5}
.route.d15 path{stroke:var(--d15)}.route.d16 path{stroke:var(--d16)}.route.d17 path{stroke:var(--d17)}.route.d17b path{stroke:var(--d17b)}
.tram{fill:none;stroke:var(--muted);stroke-width:1.5;stroke-dasharray:4 4}
.pass{fill:var(--muted)}.peak{fill:var(--muted)}
.night{fill:var(--card);stroke:var(--ink);stroke-width:2.5}
.tower{fill:var(--ink)}
.mk circle{fill:var(--card);stroke-width:2.5}.mk text{font:700 11px "Atkinson Hyperlegible",sans-serif;text-anchor:middle;fill:var(--ink)}
.mk.d15 circle{stroke:var(--d15)}.mk.d16 circle{stroke:var(--d16)}.mk.d17 circle{stroke:var(--d17)}.mk.d17b circle{stroke:var(--d17b)}
.lb{font:13px "Atkinson Hyperlegible",sans-serif;fill:var(--ink);paint-order:stroke;stroke:var(--land);stroke-width:3px;stroke-linejoin:round}
.lb.strong{font-weight:700}.lb.s,.lb.geo-s{font-size:11.5px;fill:var(--muted)}.lb.geo{font-size:11.5px;font-style:italic;fill:var(--muted);stroke:none}
.legend{display:flex;flex-wrap:wrap;gap:8px 18px;list-style:none;padding:0;margin:12px 0 0;font-size:15px;color:var(--muted)}
.legend li{display:flex;align-items:center;gap:8px}
.sw{display:inline-block;width:26px;height:4px;border-radius:2px}.sw.d15{background:var(--d15)}.sw.d16{background:var(--d16)}.sw.d17{background:var(--d17)}.sw.d17b{background:var(--d17b)}
.sw.ring{width:16px;height:16px;border-radius:50%;border:2.5px solid var(--ink);background:var(--card)}
.overview{width:100%;border-collapse:collapse;margin-top:18px;font-size:16px}
.overview th,.overview td{text-align:left;padding:10px 8px;border-bottom:1px solid var(--rule);vertical-align:top}
.overview th{font-weight:700;color:var(--muted);font-size:14px}
.overview td:first-child{border-left:5px solid;padding-left:10px;white-space:nowrap}
.overview tr.d15 td:first-child{border-color:var(--d15)}.overview tr.d16 td:first-child{border-color:var(--d16)}.overview tr.d17 td:first-child{border-color:var(--d17)}.overview tr.d18 td:first-child{border-color:var(--d18)}
.overview a{text-decoration:none;font-weight:700}
.notes-block{margin-top:18px;padding:14px 16px;background:var(--card);border-radius:10px;border:1px solid var(--rule)}
.notes-block p{margin:0 0 6px}.notes-block p:last-child{margin:0}
.day .dayhead{border-left:6px solid var(--c);padding:4px 0 4px 14px;margin-bottom:12px}
.day.d15{--c:var(--d15);--t:var(--tint-d15)}.day.d16{--c:var(--d16);--t:var(--tint-d16)}.day.d17{--c:var(--d17);--t:var(--tint-d17)}.day.d18{--c:var(--d18);--t:var(--tint-d18)}
.day h2{font-size:32px}.route{margin:2px 0 8px;color:var(--muted);font-size:17px}
.facts{display:flex;flex-wrap:wrap;gap:6px 18px;margin:0;font-size:15px}.facts div{display:flex;gap:6px}.facts dt{font-weight:700}.facts dd{margin:0}
.intro{max-width:68ch}
.stops{list-style:none;padding:0;margin:8px 0 0}
.stop{display:grid;grid-template-columns:108px 28px 1fr;gap:0 10px;padding:14px 0;border-top:1px solid var(--rule)}
.when{font-weight:700;font-size:15px;padding-top:3px;font-variant-numeric:tabular-nums}
.num{width:26px;height:26px;border-radius:50%;border:2.5px solid var(--c);display:grid;place-items:center;font-weight:700;font-size:13px;background:var(--card)}
.num.d17b{border-color:var(--d17b)}.num.none{border:0;background:none}
.num.none::after{content:"";width:8px;height:8px;border-radius:50%;background:var(--rule)}
.stop h4{font-size:19px;font-weight:600;margin:2px 0 4px}
.desc{margin:0 0 6px}.why{margin:0 0 6px}.why span{font-weight:700}
.notes{margin:0 0 8px;color:var(--muted);font-size:15px}.notes strong{color:var(--ink)}
.go{display:inline-block;font-size:15px;font-weight:700;text-decoration:none;padding:7px 12px;border-radius:8px;background:var(--t);color:var(--ink);min-height:40px}
.option{margin-top:14px;border:1px solid var(--rule);border-radius:10px;background:var(--card);padding:4px 14px}
.option.d17b{--c:var(--d17b);--t:var(--tint-d17b)}
.option summary{cursor:pointer;font-family:Literata,Georgia,serif;font-size:20px;font-weight:600;padding:10px 0;color:var(--c)}
.after{color:var(--muted);margin-top:12px}
.legs{margin:6px 0 10px;padding:12px 14px;border-radius:10px;background:var(--t)}
.legs.d17b{--t:var(--tint-d17b)}
.legs-t{margin:0 0 8px;font-weight:700;font-size:15px}
.legs ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.leg{display:block;text-decoration:none;background:var(--card);border:1.5px solid var(--c);border-radius:8px;padding:8px 12px;font-size:15px;min-height:44px}
.option.d17b .leg{border-color:var(--d17b)}
.leg-n{font-weight:700;margin-right:4px}.leg-s{display:block;color:var(--muted);font-size:13px}
.leg:focus-visible{outline:3px solid var(--c);outline-offset:2px}
.check{list-style:none;padding:0;margin:0}
.check li{border-top:1px solid var(--rule)}
.check label{display:flex;gap:12px;align-items:flex-start;padding:12px 0;cursor:pointer}
.check input{width:22px;height:22px;margin-top:2px;flex:none;accent-color:var(--d17)}
.check .when-tag{color:var(--muted);font-size:14px;display:block}
.check input:checked+span{text-decoration:line-through;color:var(--muted)}
.tips dt{font-weight:700;margin-top:12px}.tips dd{margin:2px 0 0}
.sources{font-size:15px;color:var(--muted);padding-left:20px}.sources li{margin:4px 0}
footer{padding:28px 0 48px;color:var(--muted);font-size:14px;border-top:1px solid var(--rule)}
@media (max-width:560px){.stop{grid-template-columns:28px 1fr}.when{grid-column:2;padding:0}.num{grid-row:1/3}.stop .body{grid-column:2}
.overview .hide-s{display:none}}
"""

JS = """
(function(){var KEY='turas-mor-checklist';var st={};try{st=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
document.querySelectorAll('.check input').forEach(function(cb){cb.checked=!!st[cb.id];cb.addEventListener('change',function(){st[cb.id]=cb.checked;try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}})})})();
"""


def build():
    overview_rows = [
        ("d15", "Vie 15", "Fort William", "3 h 20", "Kelpies, Trossachs, Rannoch Moor, Glencoe"),
        ("d16", "Sáb 16", "Inverness", "2 h 45", "Glenfinnan, Lago Ness, Urquhart, tarde en Inverness"),
        ("d17", "Dom 17", "Edimburgo", "4 h 15 (A) / 4 h (B)", "Clava Cairns, Loch Morlich, Queen's View y Dunkeld (A) o Wallace Monument (B)"),
        ("d18", "Lun 18", "Edimburgo", "a pie", "Calton Hill, Royal Mile, Dean Village, castillo al atardecer"),
    ]
    ov = "".join(f'<tr class="{c}"><td><a href="#{c}">{d}</a></td><td>{escape(n)}</td><td class="hide-s">{escape(t)}</td><td>{escape(e)}</td></tr>' for c, d, n, t, e in overview_rows)
    checklist = "".join(f'<li><label><input type="checkbox" id="c-{k}"><span>{escape(t)}<span class="when-tag">{escape(w)}</span></span></label></li>' for k, t, w in CHECKLIST)
    tips = "".join(f'<dt>{escape(a)}</dt><dd>{escape(b)}</dd>' for a, b in TIPS)
    sources = "".join(f'<li><a href="{escape(u)}" target="_blank" rel="noopener">{escape(t)}</a></li>' for t, u in SOURCES)
    days = "\n".join(day_html(d) for d in DAYS)

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Turas mòr · Escocia, enero 2027</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Literata:opsz,wght@7..72,600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header class="top wrap">
<h1>Turas mòr</h1>
<p class="sub">Escocia en coche, del 14 al 19 de enero de 2027</p>
<p class="gloss">«Turas mòr» significa «gran viaje» en gaélico escocés.</p>
</header>
<nav class="days" aria-label="Días"><div class="wrap">
<a href="#ruta">Ruta</a><a class="d15" href="#d15">Vie 15</a><a class="d16" href="#d16">Sáb 16</a><a class="d17" href="#d17">Dom 17</a><a class="d18" href="#d18">Lun 18</a><a href="#antes">Antes de viajar</a>
</div></nav>
<main class="wrap">
<section id="ruta">
<h2>La ruta</h2>
<p class="intro">Un bucle de unos 640 km: tres días de coche por las Highlands y uno a pie en Edimburgo. Llegamos el 14 por la noche y volamos el 19 temprano. Los números del mapa siguen el orden de las paradas de cada día.</p>
{build_map()}
<ul class="legend">
<li><span class="sw d15"></span>Día 15</li><li><span class="sw d16"></span>Día 16</li><li><span class="sw d17"></span>Día 17, opción A</li><li><span class="sw d17b"></span>Día 17, opción B</li><li><span class="sw ring"></span>Noche</li>
</ul>
<table class="overview"><thead><tr><th>Día</th><th>Noche</th><th class="hide-s">Coche</th><th>Lo esencial</th></tr></thead><tbody>{ov}</tbody></table>
<div class="notes-block">
<p><strong>Luz:</strong> amanece hacia las 8:40 y anochece hacia las 16:10. Hay claridad útil de 7:50 a 17:00, así que lo de fuera va primero y las visitas a cubierto, al final del día.</p>
<p><strong>Coche:</strong> se recoge el 15 por la mañana en el aeropuerto y se devuelve allí el 17. El 18 todo es a pie.</p>
<p><strong>Tren de Harry Potter:</strong> el Jacobite no funciona en enero; su temporada 2027 va del 5 de abril al 29 de octubre. Los trenes regulares de ScotRail sí cruzan el viaducto de Glenfinnan.</p>
</div>
</section>
{days}
<section id="antes">
<h2>Antes de viajar</h2>
<p class="intro">Reservas y comprobaciones que conviene cerrar antes del 14 de enero. Las marcas se guardan solo en este móvil o navegador.</p>
<ul class="check">{checklist}</ul>
</section>
<section id="consejos">
<h2>Consejos prácticos</h2>
<dl class="tips">{tips}</dl>
</section>
<section id="fuentes">
<h2>Fuentes</h2>
<ul class="sources">{sources}</ul>
</section>
</main>
<footer class="wrap">Actualizado el {UPDATED}. Horarios orientativos: confirmadlos antes de ir.</footer>
<script>{JS}</script>
</body>
</html>
"""


# ---------------------------------------------------------------- KML para Google My Maps
# Coordenadas aproximadas (lat, lon) de cada parada, para importar en My Maps.
COORDS = {
    "The Kelpies (Falkirk)": (56.0196, -3.7553), "Loch Lubnaig y Falls of Leny": (56.2468, -4.2442),
    "Falls of Dochart (Killin)": (56.4645, -4.3193), "Tyndrum": (56.4350, -4.7130),
    "Loch Tulla y Rannoch Moor": (56.5413, -4.7739), "Buachaille Etive Mòr": (56.6600, -4.8840),
    "Three Sisters": (56.6687, -4.9980), "Pueblo de Glencoe y Loch Leven": (56.6830, -5.1020),
    "Old Inverlochy Castle (Fort William)": (56.8323, -5.0823), "Neptune's Staircase (Banavie)": (56.8462, -5.0866),
    "Glenfinnan": (56.8719, -5.4365), "Commando Memorial (Spean Bridge)": (56.8946, -4.9363),
    "Fort Augustus": (57.1450, -4.6810), "Castillo de Urquhart": (57.3241, -4.4419),
    "Inverness con luz": (57.4660, -4.2330), "Inverness Castle Experience, Victorian Market y pubs": (57.4764, -4.2265),
    "Clava Cairns": (57.4735, -4.0742), "Loch Morlich (Glenmore)": (57.1663, -3.7039),
    "Queen's View (Loch Tummel)": (56.7168, -3.8566), "Pitlochry: presa y comida": (56.6990, -3.7402),
    "Catedral de Dunkeld": (56.5655, -3.5887), "National Wallace Monument": (56.1388, -3.9180),
    "Calton Hill": (55.9555, -3.1826), "Holyrood y Royal Mile": (55.9527, -3.1722),
    "Dean Village y Water of Leith": (55.9525, -3.2180), "Grassmarket y Victoria Street": (55.9474, -3.1960),
    "Castillo de Edimburgo": (55.9486, -3.1999), "Princes Street Gardens": (55.9505, -3.2010),
    "National Museum of Scotland, Real Mary King's Close o un tour de fantasmas": (55.9500, -3.1905),
}
NIGHTS = [("Noche 14: aeropuerto de Edimburgo", 55.9500, -3.3725), ("Noche 15: Fort William", 56.8198, -5.1052),
          ("Noche 16: Inverness", 57.4778, -4.2247), ("Noches 17 y 18: Edimburgo", 55.9533, -3.1883)]
KML_COLORS = {"d15": "ffc96f2f", "d16": "ff2b60d0", "d17": "ff6a941c", "d17b": "ff7c45c4", "d18": "ff0a79a8"}  # aabbggrr


def kml_doc(name, color, placemarks):
    pms = "".join(
        f"<Placemark><name>{escape(n)}</name><description>{escape(desc)}</description><styleUrl>#s</styleUrl>"
        f"<Point><coordinates>{lon},{lat},0</coordinates></Point></Placemark>" for n, desc, lat, lon in placemarks)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<kml xmlns="http://www.opengis.net/kml/2.2"><Document>'
            f'<name>{escape(name)}</name><Style id="s"><IconStyle><color>{color}</color></IconStyle></Style>{pms}</Document></kml>\n')


def write_kml():
    import os
    os.makedirs("kml", exist_ok=True)
    files = []
    for d in DAYS:
        groups = [(d["id"], d["date"], d["color"], d["stops"])] if "stops" in d else \
                 [(d["id"] + o["key"].lower(), f'{d["date"]}, opción {o["key"]}', o["color"], o["stops"]) for o in d["options"]]
        for fid, title, color, stops in groups:
            pms, n = [], 0
            for s in stops:
                if s[2] in COORDS:
                    n += 1
                    lat, lon = COORDS[s[2]]
                    pms.append((f"{n}. {s[2]}", f"{s[0]}. {s[3] or s[4]}", lat, lon))
            fname = f"kml/{fid}.kml"
            with open(fname, "w", encoding="utf-8") as fh:
                fh.write(kml_doc(title, KML_COLORS[color], pms))
            files.append(fname)
    with open("kml/noches.kml", "w", encoding="utf-8") as fh:
        fh.write(kml_doc("Noches", "ff2b2016", [(n, "", la, lo) for n, la, lo in NIGHTS]))
    files.append("kml/noches.kml")
    return files


if __name__ == "__main__":
    with open("index.html", "w", encoding="utf-8") as fh:
        fh.write(build())
    print("index.html generado")
    print("KML:", ", ".join(write_kml()))
