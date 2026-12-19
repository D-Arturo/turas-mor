"""Genera index.html para el viaje a Escocia (enero 2027).

Uso: python3 build.py  ->  escribe index.html en esta carpeta.
Para cambiar el itinerario, edita DAYS / CHECKLIST / TIPS / SOURCES y vuelve a ejecutar.
Cada parada lleva coordenadas (lat, lon) para el mapa; las paradas con coordenadas se numeran solas, en orden.
"""
import json
from html import escape
from urllib.parse import quote_plus

UPDATED = "19 de diciembre de 2026"
CAR_PICKUP = "9:00"  # recogida del coche el día 15 en el aeropuerto
CAR_RETURN = "18:30"  # devolución del coche el día 17 en el aeropuerto

AIRPORT = ("Aeropuerto de Edimburgo", 55.9500, -3.3725)
NIGHTS = [
    {"label": "Noche 14: aeropuerto de Edimburgo", "lat": 55.9500, "lon": -3.3725},
    {"label": "Noche 15: Fort William", "lat": 56.8198, "lon": -5.1052},
    {"label": "Noche 16: Inverness", "lat": 57.4778, "lon": -4.2247},
    {"label": "Noches 17 y 18: Edimburgo", "lat": 55.9533, "lon": -3.1883},
]


def gmaps(query):
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(query)


# Cada parada: (hora, nombre, qué se ve, por qué parar, notas (admite <strong>), búsqueda en Google Maps o None, (lat, lon) o None)
DAYS = [
    {
        "id": "d15", "tab": "Vie 15", "date": "Viernes 15", "route": "Edimburgo, Glencoe y Fort William",
        "night": "Fort William", "drive": "~3 h 20", "light": "8:45 a 16:15",
        "highlights": "Kelpies, Trossachs, Rannoch Moor y Glencoe",
        "intro": "Por los Trossachs y la A82 a través de Rannoch Moor, la entrada más espectacular a Glencoe.",
        "start": ("Edinburgh Airport", "Aeropuerto", (55.9500, -3.3725)), "end": ("Fort William", "Fort William", (56.8198, -5.1052)),
        "stops": [
            (CAR_PICKUP, "Recogida del coche en el aeropuerto", "Papeleo de la agencia y salida hacia el oeste por la M9 hacia las 9:30.",
             "A esa hora ya hay luz, así que el día empieza directamente en los Kelpies, a 30 min.", "Contad media hora para el mostrador y revisar el coche", None, None),
            ("10:00–10:30", "The Kelpies (Falkirk)", "Dos cabezas de caballo de acero de 30 m junto al canal, homenaje a los caballos que tiraban de las barcazas.",
             "Son de las mayores esculturas de caballos del mundo y, con el cielo de la mañana detrás, dan una de las mejores fotos del viaje.", "Acceso libre; con media hora basta para verlos de cerca", "The Kelpies, Falkirk", (56.0196, -3.7553)),
            ("11:20–11:40", "Loch Lubnaig y Falls of Leny", "Lago estrecho entre montañas boscosas y rápidos junto a la carretera, ya dentro del parque nacional de Loch Lomond y los Trossachs.",
             "Es el primer paisaje de Highlands del día y está en la misma carretera, sin desvíos.", "Paradas cortas pasado Callander", "Falls of Leny, Callander", (56.2468, -4.2442)),
            ("12:05–12:25", "Falls of Dochart (Killin)", "Rápidos que forma el río Dochart en mitad del pueblo, vistos desde un puente de piedra.",
             "Es una cascada que se ve sin caminar y en invierno baja con mucha agua.", "Desvío de ~10 min", "Falls of Dochart, Killin", (56.4645, -4.3193)),
            ("12:55–13:40", "Tyndrum", "Pueblo pequeño en el cruce de las carreteras hacia Glencoe y Oban.",
             "Es el último lugar cómodo para comer y repostar antes de Glencoe.", "Comida y gasolina", "Tyndrum", (56.4350, -4.7130)),
            ("13:55–14:15", "Loch Tulla y Rannoch Moor", "Lago con pinos al pie de las montañas del Black Mount y, después, una meseta de turberas y lagunas sin árboles.",
             "Es uno de los paisajes más salvajes de Gran Bretaña y se ve desde la propia carretera.", "Miradores junto a la A82", "Loch Tulla Viewpoint", (56.5413, -4.7739)),
            ("14:35–14:55", "Buachaille Etive Mòr", "Montaña en forma de pirámide (1.022 m) que vigila la entrada a Glen Coe, con una casa blanca solitaria al pie.",
             "Es la imagen más famosa de Glencoe, y con nieve impresiona aún más.", "Aparcamiento junto a la A82", "Buachaille Etive Mor, Glencoe", (56.6600, -4.8840)),
            ("15:05–15:30", "Three Sisters", "Tres crestas paralelas que caen sobre el fondo del valle de Glen Coe.",
             "Desde este mirador se entiende la escala del valle: es la vista clásica de Glencoe.", "Aparcamiento grande junto a la A82", "Three Sisters Viewpoint, Glencoe", (56.6687, -4.9980)),
            ("15:40–16:10", "Pueblo de Glencoe y Loch Leven", "Casas junto al lago donde el valle se abre hacia el mar; aquí ocurrió la masacre de Glencoe de 1692.",
             "Cierra la visita al valle con su historia y con la última luz de la tarde sobre el agua.", "Miradores junto al lago, en coche", "Glencoe village", (56.6830, -5.1020)),
            ("16:35", "Old Inverlochy Castle (Fort William)", "Ruinas de un castillo cuadrado del siglo XIII con torres en las esquinas, junto al río Lochy y con el Ben Nevis detrás.",
             "Está de camino al alojamiento y se llega con el último crepúsculo, con el Ben Nevis recortado detrás.", "Solo por fuera: el interior está cerrado mientras inspeccionan los muros. Si ya es de noche, se ve al pasar el día 16 camino de Spean Bridge", "Old Inverlochy Castle, Fort William", (56.8323, -5.0823)),
        ],
        "after": "El centro de visitantes de Glencoe tiene horario de invierno reducido: si os interesa, confirmadlo antes; lo esencial es el paisaje.",
    },
    {
        "id": "d16", "tab": "Sáb 16", "date": "Sábado 16", "route": "Glenfinnan, Lago Ness e Inverness",
        "night": "Inverness", "drive": "~2 h 45", "light": "8:45 a 16:07",
        "highlights": "Glenfinnan, Lago Ness, Urquhart y tarde en Inverness",
        "intro": "Glenfinnan al amanecer, el Gran Glen por la A82 y llegada a Inverness con casi dos horas de luz para ver la ciudad.",
        "start": ("Fort William", "Fort William", (56.8198, -5.1052)), "end": None,
        "stops": [
            ("8:00", "Neptune's Staircase (Banavie)", "Escalera de 8 esclusas del Canal de Caledonia, obra de Thomas Telford, con el Ben Nevis al fondo.",
             "Está a 5 min, en la carretera a Glenfinnan, y aprovecha las primeras luces.", "Parada rápida si ya hay luz", "Neptune's Staircase, Banavie", (56.8462, -5.0866)),
            ("8:40–10:00", "Glenfinnan", "El viaducto curvo de 21 arcos (1901) por el que pasa el tren de Harry Potter, y el monumento junto al Loch Shiel donde Bonnie Prince Charlie inició la rebelión jacobita de 1745.",
             "Reúne paisaje, historia jacobita y uno de los escenarios de cine más conocidos de Escocia.", "Con 45 min basta para el mirador del viaducto, a pocos minutos del aparcamiento; el centro de visitantes (desde las 9:30) es opcional. Los trenes de ScotRail cruzan el viaducto aunque no haya tren de vapor", "Glenfinnan Visitor Centre", (56.8719, -5.4365)),
            ("10:45–10:55", "Commando Memorial (Spean Bridge)", "Grupo escultórico de 1952 en honor a los comandos británicos que se entrenaron en esta zona en la Segunda Guerra Mundial.",
             "Es uno de los mejores miradores sobre el Ben Nevis y está junto a la carretera.", "Parada breve", "Commando Memorial, Spean Bridge", (56.8946, -4.9363)),
            ("11:30–11:50", "Fort Augustus", "Pueblo en el extremo sur del Lago Ness, atravesado por una escalera de esclusas del canal.",
             "Es la primera vista del Lago Ness; con 20 minutos basta para ver las esclusas.", "Parada corta, sin comida", "Fort Augustus Locks", (57.1450, -4.6810)),
            ("12:25–13:45", "Castillo de Urquhart", "Ruinas de una fortaleza medieval sobre un promontorio del Lago Ness, con la torre Grant y un trabuquete reconstruido.",
             "Es la postal del Lago Ness y uno de los castillos más visitados de Escocia; en invierno hay mucha menos gente.", "Invierno: 9:30–16:30. <strong>Reservad entrada y aparcamiento online.</strong> Comida en el café del castillo (confirmad su horario)", "Urquhart Castle", (57.3241, -4.4419)),
            ("14:15–16:10", "Inverness con luz", "Paseo por la orilla del río Ness hasta las Ness Islands, la catedral de St Andrew y la explanada del castillo, con vistas sobre la ciudad y el río.",
             "Es la parte de la ciudad que se pierde de noche: el río y las vistas desde el castillo.", "Paseo urbano y llano junto al río. Anochece hacia las 16:07", "Ness Islands, Inverness", (57.4660, -4.2330)),
            ("16:10–17:00", "Leakey's Bookshop", "La mayor librería de segunda mano de Escocia, con unos 100.000 libros, grabados y mapas antiguos dentro de una iglesia gaélica de 1793, con vidrieras, estufa de leña y escalera de caracol.",
             "Es un interior con mucho carácter justo cuando se va la luz, y está en Church Street, a 5 min a pie del río.", "Abre de lunes a sábado de 10:00 a 17:30; cerrad la visita antes de las 17:30. Entrada libre", "Leakey's Bookshop, Church Street, Inverness", (57.4803, -4.2286)),
            ("Desde 17:00", "Inverness Castle Experience, Victorian Market y pubs", "El castillo convertido en museo sobre las Highlands, el mercado victoriano cubierto y pubs con música tradicional.",
             "Son visitas bajo techo que aprovechan la tarde sin luz.", "El castillo abrió como museo en febrero de 2026; <strong>confirmad horario de invierno y reservad</strong>", "Inverness Castle Experience", (57.4764, -4.2265)),
        ],
        "after": "Alternativa a Urquhart: crucero por el Lago Ness con Jacobite Cruises, que opera todo el año desde Dochgarroch o Clansman Harbour (algunas opciones incluyen la visita al castillo).",
    },
    {
        "id": "d17", "tab": "Dom 17", "date": "Domingo 17", "route": "Cairngorms, Dunkeld y Stirling",
        "night": "Edimburgo", "drive": "~4 h", "light": "8:47 a 16:15",
        "highlights": "Clava Cairns, Loch Morlich, Dunkeld y Wallace Monument",
        "intro": "Clava Cairns y Loch Morlich por la mañana; después, la A9 hacia el sur hasta Dunkeld y el Wallace Monument de Stirling, con entrada antes de las 15:00.",
        "start": ("Inverness", "Inverness", (57.4778, -4.2247)), "end": None,
        "stops": [
            ("8:30–9:00", "Clava Cairns", "Necrópolis de la Edad de Bronce con túmulos de piedra y círculos de menhires entre árboles.",
             "Tiene unos 4.000 años, está a 15 min de Inverness y es una visita corta muy distinta al resto del viaje.", "Acceso libre", "Clava Cairns", (57.4735, -4.0742)),
            ("9:55–10:40", "Loch Morlich (Glenmore)", "Lago rodeado de pinar caledoniano, con una playa de arena a los pies de las montañas Cairngorm, a 15 min de Aviemore por la carretera de la estación de esquí.",
             "Es la vista más alpina del viaje: playa, bosque y cumbres que en enero suelen estar nevadas, todo desde el aparcamiento.", "~55 min desde Clava. Aparcamientos de pago junto a la playa; el principal estuvo en obras hasta abril de 2026, confirmad cuál está abierto", "Loch Morlich Beach", (57.1663, -3.7039)),
            ("10:40–12:00", "A9 hacia el sur", "Carretera que cruza los Cairngorms y baja por el valle del Tay.",
             "Es el tramo largo del día; sin paradas para llegar con tiempo a Stirling.", "~1 h 20 hasta Dunkeld", None, None),
            ("12:00–12:45", "Catedral de Dunkeld", "Catedral medieval junto al río Tay: la nave está en ruinas y el coro sigue siendo iglesia parroquial.",
             "Es una parada tranquila a la orilla del río que parte el último tramo de coche.", "Invierno 10:00–16:00, última entrada 15:30", "Dunkeld Cathedral", (56.5655, -3.5887)),
            ("12:45–13:15", "Comida rápida en Dunkeld", "Pueblo pequeño con cafés junto a la catedral.",
             "Es el último sitio cómodo para comer antes de Stirling.", "Sin reserva", None, None),
            ("14:05–15:20", "National Wallace Monument", "Torre victoriana de 67 m sobre la colina de Abbey Craig, con la espada atribuida a William Wallace y 246 escalones hasta el mirador.",
             "Desde arriba se ven el castillo de Stirling y el lugar de la batalla del puente de Stirling (1297), donde Wallace venció a los ingleses.", "~50 min desde Dunkeld. <strong>Entrad antes de las 15:00</strong> (última entrada 1 h antes del cierre). Confirmad horario de invierno y los 2 días de cierre de enero", "National Wallace Monument", (56.1388, -3.9180)),
            (CAR_RETURN, "Devolución del coche en el aeropuerto", "",
             "Termina la parte en coche.", "~45 min desde Stirling por la M9: salid hacia las 17:30. Después del Wallace quedan unas 2 h de margen. Tranvía al centro", "Edinburgh Airport", None),
        ],
        "end_point": (55.9500, -3.3725),
        "after": "Noche: cena y paseo por el Old Town iluminado.",
    },
    {
        "id": "d18", "tab": "Lun 18", "date": "Lunes 18", "route": "Edimburgo a pie",
        "night": "Edimburgo", "drive": "sin coche", "light": "8:35 a 16:15",
        "highlights": "Calton Hill, Royal Mile, Dean Village y el castillo al atardecer",
        "intro": "Lo de fuera mientras hay luz; museos y visitas guiadas a partir de las 17:00.",
        "start": None, "end": None, "mode": "walking",
        "stops": [
            ("8:00–9:15", "Calton Hill", "Colina en pleno centro con el National Monument, una réplica inacabada del Partenón, y el Nelson Monument.",
             "Es la vista clásica de Edimburgo: castillo, Old Town y Arthur's Seat de un vistazo, con la luz del amanecer.", "Escaleras de 5 min desde Princes Street", "Calton Hill, Edinburgh", (55.9555, -3.1826)),
            ("9:30–11:30", "Holyrood y Royal Mile", "El palacio de Holyroodhouse, residencia oficial de la monarquía en Escocia, y la calle que sube hasta el castillo, con sus callejones (closes) y la catedral de St Giles.",
             "Es el eje del Old Town: en una mañana se recorre la historia de la ciudad de punta a punta.", "El palacio puede cerrar por actos oficiales; consultad antes", "Palace of Holyroodhouse", (55.9527, -3.1722)),
            ("11:45–12:45", "Dean Village y Water of Leith", "Antiguo barrio de molinos junto al río, a pocos minutos de Princes Street.",
             "Muestra una cara tranquila y casi de pueblo de la ciudad, muy distinta del Old Town.", "Paseo urbano de unos 20 min desde el Old Town", "Dean Village, Edinburgh", (55.9525, -3.2180)),
            ("13:00–14:00", "Grassmarket y Victoria Street", "Antigua plaza de mercado bajo el castillo y la calle curva de fachadas de colores que sube hacia la Royal Mile.",
             "Es la mejor zona para comer cerca del castillo, y Victoria Street es de las calles más fotografiadas de la ciudad.", "Comida; Greyfriars Kirkyard al lado", "Victoria Street, Edinburgh", (55.9474, -3.1960)),
            ("14:15–16:30", "Castillo de Edimburgo", "Fortaleza sobre una roca volcánica con las joyas de la corona escocesa (Honours of Scotland), la capilla de St Margaret y las murallas sobre la ciudad.",
             "Es el monumento más importante de Escocia y, a esta hora, se ve la puesta de sol desde las murallas.", "Invierno: 9:30–17:00, última entrada 16:00. <strong>Reservad hora</strong>", "Edinburgh Castle", (55.9486, -3.1999)),
            ("16:30–17:00", "Princes Street Gardens", "Jardines en el antiguo lago que había bajo el castillo.",
             "Desde abajo se ve el castillo iluminado al anochecer.", "Acceso libre", "Princes Street Gardens", (55.9505, -3.2010)),
            ("Desde 17:00", "National Museum of Scotland, Real Mary King's Close o un tour de fantasmas", "Museo gratuito de historia escocesa, o callejones del siglo XVII enterrados bajo la Royal Mile.",
             "Llenan las horas sin luz con visitas a cubierto.", "Confirmad horarios de tarde", "The Real Mary King's Close", (55.9500, -3.1905)),
        ],
    },
]

# Paradas que se pueden saltar si vais justos (en los días de coche la regla es pasar, mirar y seguir).
OPTIONAL = {
    "Loch Lubnaig y Falls of Leny", "Falls of Dochart (Killin)", "Old Inverlochy Castle (Fort William)",
    "Neptune's Staircase (Banavie)", "Commando Memorial (Spean Bridge)", "Castillo de Urquhart",
    "Inverness Castle Experience, Victorian Market y pubs",
    "Loch Morlich (Glenmore)", "Catedral de Dunkeld",
}

# Qué recortar primero en cada día de coche.
CUT = {
    "d15": "Con la recogida a las 9:00 el día va justo de luz. Saltad primero Falls of Dochart (os ahorráis el desvío) y después Loch Lubnaig; Old Inverlochy se puede ver el día 16 al pasar. Rannoch Moor, el Buachaille, Three Sisters y Glencoe son el motivo del día.",
    "d16": "No entréis en Urquhart: el castillo se ve desde la carretera y se puede comer en Drumnadrochit, a 3 km. Neptune's Staircase y el Commando Memorial también se pueden saltar.",
    "d17": "Saltad Loch Morlich (unos 30 min de desvío) y la visita a la catedral de Dunkeld. Clava Cairns y el Wallace Monument son el plan del día.",
}

CHECKLIST = [
    ("urquhart", "Reservar entrada y aparcamiento del castillo de Urquhart", "Día 16"),
    ("urquhart-cafe", "Confirmar el horario de invierno del café de Urquhart", "Día 16"),
    ("inverness-castle", "Reservar el Inverness Castle Experience y confirmar su horario de invierno", "Día 16"),
    ("morlich", "Confirmar qué aparcamiento de Loch Morlich está abierto", "Día 17"),
    ("wallace", "Confirmar el horario de invierno del Wallace Monument y que no cierre por mantenimiento", "Día 17"),
    ("edinburgh-castle", "Reservar hora en el castillo de Edimburgo, hacia las 14:15", "Día 18"),
    ("tram", "Comprobar el primer tranvía al aeropuerto o reservar taxi", "Día 19"),
]

TIPS = [
    ("Carreteras", "En enero puede haber nieve o hielo en Rannoch Moor (A82) y en el puerto de Drumochter (A9). Mirad Traffic Scotland y el parte del tiempo cada mañana. Se conduce por la izquierda."),
    ("Sin cobertura", "En tramos como Rannoch Moor o Glencoe el móvil puede quedarse sin datos. Descargad la zona en Google Maps antes de salir."),
    ("Comidas", "En invierno muchos cafés rurales cierran pronto o algunos días. Llevad algo de picar en el coche."),
    ("Coche", "Recogida en el aeropuerto el 15 a primera hora; devolución el domingo 17 por la tarde en el aeropuerto."),
    ("Vuelo del 19", "Si sale muy temprano, comprobad el primer tranvía al aeropuerto o reservad taxi (25–30 min desde el centro)."),
    ("Ropa", "Máximas de unos 6 °C y lluvia frecuente. Impermeable y calzado con buena suela para suelos mojados."),
]

SOURCES = [
    ("Horario de Urquhart Castle (Historic Environment Scotland)", "https://www.historicenvironment.scot/visit-a-place/places/urquhart-castle/access/"),
    ("Glenfinnan: planificar la visita (NTS)", "https://www.nts.org.uk/visit/places/glenfinnan-monument/planning-your-visit"),
    ("Horario del castillo de Edimburgo", "https://edinburghcastle.scot/visit/opening-hours"),
    ("The Jacobite, temporada 2027 (West Coast Railways)", "https://westcoastrailways.co.uk"),
    ("Cruceros por el Lago Ness (Jacobite Cruises)", "https://jacobite.co.uk/tours/contemplation"),
    ("National Wallace Monument: preguntas frecuentes", "https://www.nationalwallacemonument.com/plan-your-visit/faqs/"),
    ("Catedral de Dunkeld: horario de invierno (HES)", "https://historicenvironment.scot/about-us/news/dunkeld-cathedral-grounds-reopen-to-the-public"),
    ("Leakey's Bookshop: horario (Inverness Courier)", "https://inverness-courier.co.uk/news/coronavirus/open-for-business/leakeys-bookshop"),
    ("Old Inverlochy Castle: acceso (Parks & Gardens UK)", "https://www.parksandgardens.org/places/old-inverlochy-castle"),
    ("Inverness Castle Experience: apertura (VisitScotland)", "https://www.visitscotland.org/news/inverness-castle-experience"),
    ("Loch Morlich Beach (Forestry and Land Scotland)", "https://forestryandland.gov.scot/loch-morlich-beach"),
    ("Orto y ocaso en Fort William en enero (weather2travel)", "https://weather2travel.com/scotland/fort-william/january/?Units=1"),
    ("Orto y ocaso en Inverness en enero (whereandwhen)", "https://www.whereandwhen.net/when/europe/united-kingdom/inverness/month/january/"),
    ("Mapa: OpenFreeMap y MapLibre, con datos de OpenStreetMap", "https://openfreemap.org"),
]


# ---------------------------------------------------------------- tramos de Google Maps

SHORT = {"Devolución del coche en el aeropuerto": "Aeropuerto", "Inverness Castle Experience, Victorian Market y pubs": "castillo de Inverness",
         "National Museum of Scotland, Real Mary King's Close o un tour de fantasmas": "Mary King's Close"}


def short(name):
    return SHORT.get(name, name.split(" (")[0].split(":")[0].split(" y ")[0])


def legs(d):
    """Tramos con, como mucho, 3 paradas intermedias: el límite de Google Maps al abrir en el navegador del móvil."""
    mode = d.get("mode", "driving")
    pts = ([d["start"][:2]] if d["start"] else []) + [(s[5], short(s[1])) for s in d["stops"] if s[5]] + ([d["end"][:2]] if d["end"] else [])
    pts = [p for i, p in enumerate(pts) if i == 0 or p[0] != pts[i - 1][0]]
    out, i = [], 0
    while i < len(pts) - 1:
        j = min(i + 4, len(pts) - 1)
        seg = pts[i:j + 1]
        url = ("https://www.google.com/maps/dir/?api=1&travelmode=" + mode + "&origin=" + quote_plus(seg[0][0]) +
               "&destination=" + quote_plus(seg[-1][0]))
        if len(seg) > 2:
            url += "&waypoints=" + quote_plus("|".join(p[0] for p in seg[1:-1]))
        out.append((url, seg[0][1], seg[-1][1], len(seg) - 2))
        i = j
    return out


# ---------------------------------------------------------------- datos del mapa

def numbered(d):
    """Devuelve las paradas con su número (solo las que tienen coordenadas)."""
    n, out = 0, []
    for s in d["stops"]:
        num = None
        if s[6]:
            n += 1
            num = n
        out.append((num, s))
    return out


def map_data():
    days = []
    for d in DAYS:
        stops = [{"id": f'{d["id"]}-{num}', "n": num, "name": s[1], "time": s[0], "lat": s[6][0], "lon": s[6][1],
                  "opt": s[1] in OPTIONAL, "url": gmaps(s[5]) if s[5] else None} for num, s in numbered(d) if num]
        line = ([list(d["start"][2])] if d["start"] else []) + [[x["lat"], x["lon"]] for x in stops]
        if d["end"]:
            line.append(list(d["end"][2]))
        if d.get("end_point"):
            line.append(list(d["end_point"]))
        days.append({"id": d["id"], "label": d["date"], "stops": stops, "line": [[lo, la] for la, lo in line]})
    return {"days": days, "nights": NIGHTS}


# ---------------------------------------------------------------- html

def stop_html(d, num, s):
    time, name, desc, why, notes, q, _ = s
    opt = name in OPTIONAL
    if num:
        badge = (f'<button class="badge{" opt" if opt else ""}" type="button" data-stop="{d["id"]}-{num}" '
                 f'aria-label="Ver la parada {num} en el mapa">{num}</button>')
    else:
        badge = '<span class="badge badge-off" aria-hidden="true"></span>'
    tag = '<span class="tag">Si da tiempo</span>' if opt else ''
    parts = [f'<li class="stop{"" if num else " minor"}{" is-opt" if opt else ""}">', badge, '<div class="stop-body">',
             f'<p class="stop-time">{escape(time)}{tag}</p>', f'<h3>{escape(name)}</h3>']
    if desc:
        parts.append(f'<p class="desc">{escape(desc)}</p>')
    if why:
        parts.append(f'<p class="why"><b>Por qué parar.</b> {escape(why)}</p>')
    if notes:
        parts.append(f'<p class="notes">{notes}</p>')
    if q:
        parts.append(f'<a class="gm" href="{gmaps(q)}" target="_blank" rel="noopener">Abrir en Google Maps</a>')
    parts.append('</div></li>')
    return "".join(parts)


def legs_html(d):
    verb = "a pie" if d.get("mode") == "walking" else "en coche"
    items = "".join(
        f'<li><a class="leg" href="{escape(u)}" target="_blank" rel="noopener"><span class="leg-n">Tramo {n}</span>'
        f'<span class="leg-r">{escape(a)} a {escape(b)}</span><span class="leg-s">{k} parada{"s" if k != 1 else ""} intermedia{"s" if k != 1 else ""}</span></a></li>'
        for n, (u, a, b, k) in enumerate(legs(d), 1))
    return f'<div class="legs"><h3 class="legs-t">Navegar {verb} con Google Maps</h3><ul>{items}</ul></div>'


def day_panel(d):
    return "\n".join([
        f'<section class="panel day {d["id"]}" id="{d["id"]}" data-panel="{d["id"]}" aria-labelledby="h-{d["id"]}">',
        f'<header class="day-head"><h2 id="h-{d["id"]}">{escape(d["date"])}</h2><p class="day-route">{escape(d["route"])}</p>',
        '<dl class="facts">',
        f'<div><dt>Noche</dt><dd>{escape(d["night"])}</dd></div>',
        f'<div><dt>Coche</dt><dd>{escape(d["drive"])}</dd></div>',
        f'<div><dt>Luz</dt><dd>{escape(d["light"])}</dd></div>',
        '</dl></header>',
        f'<p class="lead">{escape(d["intro"])}</p>',
        (f'<p class="cut"><b>Si vais justos.</b> {escape(CUT[d["id"]])}'
         f' <span>Las paradas con borde discontinuo son las que se pueden saltar.</span></p>') if d["id"] in CUT else "",
        legs_html(d),
        '<ol class="timeline">' + "".join(stop_html(d, num, s) for num, s in numbered(d)) + '</ol>',
        f'<p class="after">{escape(d["after"])}</p>' if d.get("after") else "",
        '</section>'])


CSS = r"""
:root{
  --paper:#f3f4f2;--panel:#ffffff;--ink:#1a2229;--muted:#5a6570;--rule:#e1e5e3;--soft:#eef1ef;
  --d15:#257de0;--d16:#f47230;--d17:#00a888;--d18:#e24d8b;
  --hdr:64px;color-scheme:light}
@media (prefers-color-scheme:dark){:root{
  --paper:#141516;--panel:#1c1e20;--ink:#ecefee;--muted:#a3acb3;--rule:#2d3134;--soft:#24272a;
  --d15:#338ced;--d16:#e76624;--d17:#00a888;--d18:#e24d8b;color-scheme:dark}}
*{box-sizing:border-box}
html{scroll-padding-top:calc(var(--hdr) + 12px)}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 "Atkinson Hyperlegible",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:Literata,Georgia,serif;margin:0;line-height:1.2}
a{color:inherit}
:focus-visible{outline:3px solid var(--d15);outline-offset:2px}

/* barra superior */
.bar{position:sticky;top:0;z-index:20;height:var(--hdr);display:flex;align-items:center;gap:28px;padding:0 24px;background:var(--panel);border-bottom:1px solid var(--rule)}
.brand{display:flex;align-items:baseline;gap:14px;flex:none}
.brand h1{font-size:28px;font-weight:600;letter-spacing:-.01em}
.brand p{margin:0;color:var(--muted);font-size:15px}
.tabs{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;margin-left:auto}
.tabs::-webkit-scrollbar{display:none}
.tab{flex:none;display:flex;align-items:center;gap:8px;padding:8px 14px;border-radius:8px;text-decoration:none;font-size:15px;color:var(--muted);font-weight:700;min-height:40px}
.tab:hover{background:var(--soft);color:var(--ink)}
.tab[aria-selected="true"]{background:var(--soft);color:var(--ink);box-shadow:inset 0 -3px 0 var(--c,var(--ink))}
.tab .sw{width:10px;height:10px;border-radius:50%;background:var(--c)}
.tab.d15{--c:var(--d15)}.tab.d16{--c:var(--d16)}.tab.d17{--c:var(--d17)}.tab.d18{--c:var(--d18)}

/* disposición: mapa fijo a la izquierda, contenido a la derecha */
.app{display:grid;grid-template-columns:minmax(0,1fr) minmax(460px,600px)}
.mapcol{position:sticky;top:var(--hdr);height:calc(100dvh - var(--hdr));border-right:1px solid var(--rule)}
#map{position:absolute;inset:0;background:var(--soft)}
.map-msg{position:absolute;inset:0;display:grid;place-items:center;padding:24px;text-align:center;color:var(--muted)}
.map-msg[hidden]{display:none}
.legend{position:absolute;left:12px;bottom:12px;z-index:2;background:var(--panel);border:1px solid var(--rule);border-radius:10px;padding:10px 12px;font-size:13px;max-width:290px;box-shadow:0 1px 3px rgb(0 0 0 / .08)}
.legend ul{list-style:none;margin:0 0 6px;padding:0;display:flex;flex-wrap:wrap;gap:4px 12px}
.legend li{display:flex;align-items:center;gap:6px}
.legend .ln{width:18px;height:4px;border-radius:2px;background:var(--c)}
.legend .ring{width:12px;height:12px;border-radius:50%;border:2.5px solid var(--ink);background:var(--panel)}
.legend p{margin:0;color:var(--muted)}
.panels{background:var(--panel);min-height:calc(100dvh - var(--hdr))}
.panel{padding:28px 32px 40px}
.js .panel{display:none}.js .panel.on{display:block}

/* marcadores del mapa */
.mk{width:26px;height:26px;border-radius:50%;border:3px solid var(--c);background:#fff;color:#1a2229;font:700 12px "Atkinson Hyperlegible",system-ui,sans-serif;display:grid;place-items:center;cursor:pointer;padding:0;box-shadow:0 1px 3px rgb(0 0 0 / .25);transition:opacity .2s}
.mk.dim{opacity:.28}
.mk-night{width:18px;height:18px;border:3px solid #1a2229;background:#fff;border-radius:50%;box-shadow:0 0 0 2px #fff}
.maplibregl-popup-content{font:14px/1.45 "Atkinson Hyperlegible",system-ui,sans-serif;color:#1a2229;padding:10px 12px;border-radius:8px}
.maplibregl-popup-content b{display:block;font-size:15px}
.maplibregl-popup-content a{display:inline-block;margin-top:4px;font-weight:700}

/* resumen */
.intro-big{font-family:Literata,Georgia,serif;font-size:22px;line-height:1.4;margin:0 0 20px;max-width:34ch}
.overview{list-style:none;margin:0 0 24px;padding:0;display:grid;gap:8px}
.overview a{display:grid;grid-template-columns:64px 1fr;gap:2px 14px;text-decoration:none;padding:12px 14px;border-radius:10px;border:1px solid var(--rule);border-left:6px solid var(--c)}
.overview a:hover{background:var(--soft)}
.overview .o-day{grid-row:1/3;font-weight:700;font-size:15px;padding-top:1px}
.overview .o-route{font-weight:700}
.overview .o-meta{color:var(--muted);font-size:14px}
.overview .d15{--c:var(--d15)}.overview .d16{--c:var(--d16)}.overview .d17{--c:var(--d17)}.overview .d18{--c:var(--d18)}
.keyfacts{display:grid;gap:12px;margin:0}
.keyfacts div{padding:12px 14px;background:var(--soft);border-radius:10px}
.keyfacts dt{font-weight:700}.keyfacts dd{margin:2px 0 0;color:var(--ink)}

/* día */
.day.d15{--c:var(--d15)}.day.d16{--c:var(--d16)}.day.d17{--c:var(--d17)}.day.d18{--c:var(--d18)}
.day-head{margin-bottom:14px}
.day-head h2{font-size:40px;font-weight:600;letter-spacing:-.01em;display:flex;align-items:center;gap:12px}
.day-head h2::before{content:"";width:14px;height:14px;border-radius:50%;background:var(--c);flex:none}
.day-route{margin:4px 0 12px;color:var(--muted);font-size:17px}
.facts{display:flex;flex-wrap:wrap;gap:8px;margin:0}
.facts div{display:flex;gap:6px;padding:6px 10px;border-radius:8px;background:var(--soft);font-size:14px}
.facts dt{font-weight:700}.facts dd{margin:0}
.lead{margin:0 0 16px;max-width:62ch}
.legs{margin:0 0 22px}
.legs-t{font-family:inherit;font-size:14px;font-weight:700;color:var(--muted);margin:0 0 8px}
.legs ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:8px}
.leg{display:flex;flex-direction:column;height:100%;text-decoration:none;padding:9px 12px;border-radius:10px;border:1.5px solid var(--c);background:var(--panel);min-height:44px}
.leg:hover{background:var(--soft)}
.leg-n{font-weight:700;font-size:13px;color:var(--c)}
.leg-r{font-weight:700;font-size:15px}
.leg-s{color:var(--muted);font-size:13px}
@media (prefers-color-scheme:dark){.leg-n{color:var(--ink)}}

/* línea de tiempo */
.timeline{list-style:none;margin:0;padding:0;position:relative}
.timeline::before{content:"";position:absolute;left:15px;top:14px;bottom:14px;width:2px;background:var(--c);opacity:.35}
.stop{display:grid;grid-template-columns:32px 1fr;gap:14px;padding:0 0 22px;position:relative}
.badge{width:32px;height:32px;border-radius:50%;border:3px solid var(--c);background:var(--panel);color:var(--ink);font:700 14px "Atkinson Hyperlegible",system-ui,sans-serif;display:grid;place-items:center;cursor:pointer;padding:0;position:relative;z-index:1}
.badge:hover{background:var(--c);color:#fff}
.badge-off{width:14px;height:14px;margin:9px;border-width:2px;cursor:default}
.badge.opt{border-style:dashed}
.tag{display:inline-block;margin-left:10px;padding:1px 8px;border-radius:999px;border:1px dashed var(--muted);font-size:12px;font-weight:700;color:var(--muted);vertical-align:1px}
.cut{margin:0 0 18px;padding:12px 14px;border-radius:10px;background:var(--soft);border-left:4px solid var(--c);font-size:15px}
.cut span{display:block;margin-top:4px;color:var(--muted);font-size:14px}
.mk.opt{border-style:dashed}
.legend .ring.opt{border:2.5px dashed var(--ink)}
.stop-time{margin:4px 0 2px;font-weight:700;font-size:14px;color:var(--muted);font-variant-numeric:tabular-nums}
.stop h3{font-size:19px;font-weight:600;margin:0 0 4px}
.stop.minor h3{font-size:17px}
.desc,.why{margin:0 0 6px}
.why b{font-weight:700}
.notes{margin:0 0 8px;color:var(--muted);font-size:14px}
.notes strong{color:var(--ink)}
.gm{font-size:14px;font-weight:700;color:var(--ink);text-decoration-color:var(--c);text-decoration-thickness:2px;text-underline-offset:3px}
.after{margin:4px 0 0 46px;color:var(--muted);font-size:15px}

/* preparativos */
.panel h2.sec{font-size:30px;font-weight:600;margin:0 0 6px}
.panel .sub{color:var(--muted);margin:0 0 14px}
.check{list-style:none;margin:0 0 32px;padding:0}
.check li{border-top:1px solid var(--rule)}
.check label{display:flex;gap:12px;align-items:flex-start;padding:12px 2px;cursor:pointer}
.check input{width:22px;height:22px;margin:2px 0 0;flex:none;accent-color:var(--d17)}
.check small{display:block;color:var(--muted);font-size:13px}
.check input:checked+span{text-decoration:line-through;color:var(--muted)}
.tips{display:grid;gap:10px;margin:0 0 32px}
.tips div{padding:12px 14px;background:var(--soft);border-radius:10px}
.tips dt{font-weight:700}.tips dd{margin:2px 0 0}
.sources{margin:0;padding-left:18px;color:var(--muted);font-size:14px}.sources li{margin:3px 0}
.foot{padding:20px 32px 32px;color:var(--muted);font-size:13px;border-top:1px solid var(--rule)}

/* móvil y tableta */
@media (max-width:980px){
  html{scroll-padding-top:64px}
  /* la cabecera se pega con top negativo: el título se va al hacer scroll y las pestañas se quedan */
  .bar{position:sticky;top:-78px;height:auto;display:block;padding:14px 16px 0}
  .brand{flex-direction:column;align-items:flex-start;gap:2px;height:64px}
  .brand h1{font-size:30px}
  .tabs{margin:0 -16px;padding:6px 12px;border-top:1px solid var(--rule)}
  .panels{min-height:0}
  .app{display:block}
  .mapcol{position:relative;top:auto;height:52vh;min-height:320px;border-right:0;border-bottom:1px solid var(--rule)}
  .legend{left:8px;bottom:28px;right:auto;max-width:calc(100% - 16px);padding:6px 10px}
  .legend ul{margin:0}
  .legend p{display:none}
  .mapcol{overflow:hidden}
  .panel{padding:22px 16px 32px}
  .day-head h2{font-size:32px}
  .foot{padding:18px 16px 28px}
}
@media (prefers-reduced-motion:reduce){.mk{transition:none}}
"""

JS = r"""
(function(){
  document.documentElement.classList.add('js');
  var DATA = __DATA__;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var dark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  var css = getComputedStyle(document.documentElement);
  function col(id){ return css.getPropertyValue('--' + id).trim(); }

  /* pestañas */
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.tab'));
  var panels = Array.prototype.slice.call(document.querySelectorAll('.panel'));
  function show(id, push){
    if (!document.getElementById(id) || !document.querySelector('[data-panel="' + id + '"]')) id = 'resumen';
    panels.forEach(function(p){ p.classList.toggle('on', p.dataset.panel === id); });
    tabs.forEach(function(t){ t.setAttribute('aria-selected', t.dataset.tab === id ? 'true' : 'false'); });
    if (push) history.replaceState(null, '', '#' + id);
    focusMap(id);
  }
  function toTop(){
    /* en ordenador, al principio del contenido; en el móvil, al mapa, que acaba de cambiar */
    var y = window.innerWidth > 980 ? 0 : document.querySelector('.mapcol').getBoundingClientRect().top + window.scrollY - 52;
    window.scrollTo({top: Math.max(0, y), behavior: reduce ? 'auto' : 'smooth'});
  }
  tabs.forEach(function(t){ t.addEventListener('click', function(e){ e.preventDefault(); show(t.dataset.tab, true); toTop(); }); });
  document.querySelectorAll('[data-go]').forEach(function(a){ a.addEventListener('click', function(e){ e.preventDefault(); show(a.dataset.go, true); toTop(); }); });

  /* lista de comprobación */
  var KEY = 'turas-mor-checklist', st = {};
  try { st = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) {}
  document.querySelectorAll('.check input').forEach(function(cb){
    cb.checked = !!st[cb.id];
    cb.addEventListener('change', function(){ st[cb.id] = cb.checked; try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} });
  });

  /* mapa */
  var map = null, ready = false, pending = null, MK = {}, msg = document.getElementById('map-msg');
  function boundsOf(points){
    var b = new maplibregl.LngLatBounds();
    points.forEach(function(p){ b.extend(p); });
    return b;
  }
  function allPoints(){
    var pts = [];
    DATA.days.forEach(function(d){ d.line.forEach(function(p){ pts.push(p); }); });
    return pts;
  }
  function focusMap(id){
    if (!ready) { pending = id; return; }
    var day = DATA.days.filter(function(d){ return d.id === id; })[0];
    Object.keys(MK).forEach(function(k){ MK[k].el.classList.toggle('dim', !!day && MK[k].day !== id); });
    DATA.days.forEach(function(d){ map.setPaintProperty('line-' + d.id, 'line-opacity', !day || d.id === id ? 0.9 : 0.15); });
    var pts = day ? day.line : allPoints();
    var pad = window.innerWidth > 980 ? 60 : 36;
    map.fitBounds(boundsOf(pts), {padding: {top: pad, bottom: pad + (window.innerWidth > 980 ? 70 : 80), left: pad, right: pad}, maxZoom: 13.5, duration: reduce ? 0 : 900});
  }
  function goStop(id){
    var m = MK[id]; if (!m || !ready) return;
    if (window.innerWidth <= 980) document.querySelector('.mapcol').scrollIntoView({behavior: reduce ? 'auto' : 'smooth'});
    map.flyTo({center: m.ll, zoom: Math.max(map.getZoom(), 11), duration: reduce ? 0 : 900});
    Object.keys(MK).forEach(function(k){ var p = MK[k].marker.getPopup(); if (k !== id && p.isOpen()) p.remove(); });
    if (!m.marker.getPopup().isOpen()) m.marker.togglePopup();
  }
  document.querySelectorAll('.badge[data-stop]').forEach(function(b){ b.addEventListener('click', function(){ goStop(b.dataset.stop); }); });

  function popup(title, sub, url){
    var box = document.createElement('div');
    var t = document.createElement('b'); t.textContent = title; box.appendChild(t);
    if (sub) { var s = document.createElement('span'); s.textContent = sub; box.appendChild(s); }
    if (url) { box.appendChild(document.createElement('br')); var a = document.createElement('a'); a.href = url; a.target = '_blank'; a.rel = 'noopener'; a.textContent = 'Abrir en Google Maps'; box.appendChild(a); }
    return new maplibregl.Popup({offset: 16, maxWidth: '260px'}).setDOMContent(box);
  }

  try {
    if (typeof maplibregl === 'undefined') throw new Error('no maplibre');
    map = new maplibregl.Map({
      container: 'map',
      style: 'https://tiles.openfreemap.org/styles/' + (dark ? 'dark' : 'positron'),
      bounds: boundsOf(allPoints()), fitBoundsOptions: {padding: 40},
      attributionControl: {compact: true}, cooperativeGestures: window.innerWidth <= 980
    });
    map.addControl(new maplibregl.NavigationControl({showCompass: false}), 'top-right');
    map.on('load', function(){
      DATA.days.forEach(function(d){
        map.addSource('line-' + d.id, {type: 'geojson', data: {type: 'Feature', properties: {}, geometry: {type: 'LineString', coordinates: d.line}}});
        map.addLayer({id: 'line-' + d.id, type: 'line', source: 'line-' + d.id,
          layout: {'line-cap': 'round', 'line-join': 'round'},
          paint: {'line-color': col(d.id), 'line-width': 3, 'line-opacity': 0.9}});
      });
      DATA.nights.forEach(function(n){
        var el = document.createElement('div'); el.className = 'mk-night'; el.title = n.label;
        new maplibregl.Marker({element: el}).setLngLat([n.lon, n.lat]).setPopup(popup(n.label, '', null)).addTo(map);
      });
      DATA.days.forEach(function(d){
        d.stops.forEach(function(s){
          var el = document.createElement('button'); el.type = 'button'; el.className = 'mk' + (s.opt ? ' opt' : ''); el.textContent = s.n;
          el.style.setProperty('--c', col(d.id)); el.setAttribute('aria-label', d.label + ', parada ' + s.n + ': ' + s.name);
          var mk = new maplibregl.Marker({element: el}).setLngLat([s.lon, s.lat]).setPopup(popup(s.n + '. ' + s.name, ' ' + d.label + ', ' + s.time, s.url)).addTo(map);
          MK[s.id] = {marker: mk, el: el, day: d.id, ll: [s.lon, s.lat]};
        });
      });
      ready = true;
      focusMap(pending || currentTab());
    });
    map.on('error', function(e){ if (!ready && msg) { msg.hidden = false; } });
  } catch (e) {
    if (msg) msg.hidden = false;
  }

  function currentTab(){ var h = location.hash.replace('#', ''); return document.querySelector('[data-panel="' + h + '"]') ? h : 'resumen'; }
  show(currentTab(), false);
})();
"""


def build():
    tabs = ['<a class="tab" role="tab" href="#resumen" data-tab="resumen">Resumen</a>'] + [
        f'<a class="tab {d["id"]}" role="tab" href="#{d["id"]}" data-tab="{d["id"]}"><span class="sw" aria-hidden="true"></span>{escape(d["tab"])}</a>' for d in DAYS
    ] + ['<a class="tab" role="tab" href="#preparativos" data-tab="preparativos">Preparativos</a>']
    overview = "".join(
        f'<li class="{d["id"]}"><a href="#{d["id"]}" data-go="{d["id"]}"><span class="o-day">{escape(d["tab"])}</span>'
        f'<span class="o-route">{escape(d["highlights"])}</span><span class="o-meta">Noche en {escape(d["night"])}. Coche: {escape(d["drive"])}.</span></a></li>'
        for d in DAYS)
    legend_days = "".join(f'<li><span class="ln" style="--c:var(--{d["id"]})"></span>{escape(d["tab"])}</li>' for d in DAYS)
    checklist = "".join(f'<li><label><input type="checkbox" id="c-{k}"><span>{escape(t)}<small>{escape(w)}</small></span></label></li>' for k, t, w in CHECKLIST)
    tips = "".join(f'<div><dt>{escape(a)}</dt><dd>{escape(b)}</dd></div>' for a, b in TIPS)
    sources = "".join(f'<li><a href="{escape(u)}" target="_blank" rel="noopener">{escape(t)}</a></li>' for t, u in SOURCES)
    days = "\n".join(day_panel(d) for d in DAYS)
    js = JS.replace("__DATA__", json.dumps(map_data(), ensure_ascii=False))

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Turas mòr: Escocia, enero 2027</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Literata:opsz,wght@7..72,600&display=swap" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.2/dist/maplibre-gl.css" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header class="bar">
<div class="brand"><h1 title="«Gran viaje» en gaélico escocés">Turas mòr</h1><p>Escocia en coche, del 14 al 19 de enero de 2027</p></div>
<nav class="tabs" role="tablist" aria-label="Secciones">{"".join(tabs)}</nav>
</header>
<div class="app">
<div class="mapcol">
<div id="map" role="region" aria-label="Mapa del viaje"></div>
<p class="map-msg" id="map-msg" hidden>El mapa no ha podido cargarse. Comprueba la conexión; los enlaces a Google Maps de cada parada siguen funcionando.</p>
<div class="legend"><ul>{legend_days}<li><span class="ring"></span>Noche</li><li><span class="ring opt"></span>Si da tiempo</li></ul>
<p>Las líneas unen las paradas en orden. La ruta por carretera está en los tramos de Google Maps de cada día.</p></div>
</div>
<main class="panels">
<section class="panel" id="resumen" data-panel="resumen" aria-labelledby="h-resumen">
<h2 class="sec" id="h-resumen">Cuatro días, un bucle por las Highlands</h2>
<p class="intro-big">Unos 640 km en coche del 15 al 17 y un día a pie en Edimburgo. Llegamos el 14 por la noche y volamos el 19 temprano.</p>
<ul class="overview">{overview}</ul>
<dl class="keyfacts">
<div><dt>Luz</dt><dd>Amanece hacia las 8:40 y anochece hacia las 16:10. Lo de fuera va primero; las visitas a cubierto, al final del día.</dd></div>
<div><dt>Coche</dt><dd>Se recoge el 15 a las {CAR_PICKUP} en el aeropuerto y se devuelve allí el 17 a las {CAR_RETURN}. El 18 todo es a pie.</dd></div>
<div><dt>Tren de Harry Potter</dt><dd>El Jacobite no funciona en enero; su temporada 2027 va del 5 de abril al 29 de octubre. Los trenes regulares de ScotRail sí cruzan el viaducto de Glenfinnan.</dd></div>
</dl>
</section>
{days}
<section class="panel" id="preparativos" data-panel="preparativos" aria-labelledby="h-prep">
<h2 class="sec" id="h-prep">Antes de viajar</h2>
<p class="sub">Reservas y comprobaciones para cerrar antes del 14 de enero. Las marcas se guardan solo en tu navegador.</p>
<ul class="check">{checklist}</ul>
<h2 class="sec">Consejos prácticos</h2>
<dl class="tips">{tips}</dl>
<h2 class="sec">Fuentes</h2>
<ul class="sources">{sources}</ul>
</section>
<p class="foot">Actualizado el {UPDATED}. Horarios orientativos: confirmadlos antes de ir.</p>
</main>
</div>
<script src="https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.2/dist/maplibre-gl.js"></script>
<script>{js}</script>
</body>
</html>
"""


if __name__ == "__main__":
    with open("index.html", "w", encoding="utf-8") as fh:
        fh.write(build())
    print("index.html generado")
