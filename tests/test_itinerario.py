"""Ejecuta las specs que se comprueban sobre los datos y el HTML generado, sin navegador.

Qué se comprueba está en specs/*.feature; aquí solo está cómo. Un fichero nuevo en specs/ se carga solo,
y si a una frase le falta su función, el test falla.
"""
import os
import re
import shutil
import subprocess
from html import unescape
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pytest
from pytest_bdd import given, parsers, scenarios, then

import build

ROOT = Path(__file__).resolve().parent.parent
APARTE = {"pagina.feature", "informacion.feature", "web_publicada.feature"}  # las ejecutan test_pagina.py y web_publicada.py
scenarios(*sorted(str(f) for f in (ROOT / "specs").glob("**/*.feature") if f.name not in APARTE))

def html():
    """La página tal como la genera build.py."""
    return build.build()

# Escocia continental, con margen.
LAT_MIN, LAT_MAX = 55.5, 58.8
LON_MIN, LON_MAX = -6.5, -1.5


def check(problems):
    """Falla con todos los problemas a la vez, no solo con el primero."""
    problems = list(problems)
    assert not problems, "\n".join(problems)


def stops(days):
    for d in days:
        for s in d["stops"]:
            yield d["id"], s


def span(stop):
    """Minutos de inicio y fin; si solo hay una hora, coinciden."""
    hours = [int(h) * 60 + int(m) for h, m in re.findall(r"(\d{1,2}):(\d{2})", stop[0])]
    assert hours, f"No encuentro una hora en «{stop[0]}» ({stop[1]})"
    return hours[0], hours[-1]


def in_scotland(lat, lon):
    return LAT_MIN <= lat <= LAT_MAX and LON_MIN <= lon <= LON_MAX


def day_html(d):
    return re.search(rf'<section class="panel day {d["id"]}"[\s\S]*?</section>', html()).group(0)


def legs(d):
    """Tramos tal como se publican: (enlace, parámetros, lugares por los que pasa)."""
    hrefs = [unescape(h) for h in re.findall(r'<a class="leg" href="([^"]+)"', day_html(d))]
    assert hrefs, f'{d["id"]}: no hay tramos de Google Maps'
    for href in hrefs:
        url = urlparse(href)
        q = parse_qs(url.query)
        assert (url.netloc, url.path, q.get("api")) == ("www.google.com", "/maps/dir/", ["1"]), f'{d["id"]}: enlace de tramo inesperado: {href}'
        assert "origin" in q and "destination" in q, f'{d["id"]}: a un tramo le falta origen o destino: {href}'
        yield href, q, q["origin"] + (q["waypoints"][0].split("|") if "waypoints" in q else []) + q["destination"]


# ---------------------------------------------------------------- dado

@given("todos los días", target_fixture="days")
def _():
    return build.DAYS


@given(parsers.re(r"(?:el día|los días) (?P<numbers>\d[\d, y]*)"), target_fixture="days")
def _(numbers):
    ids = [f"d{n}" for n in re.findall(r"\d+", numbers)]
    found = [d for d in build.DAYS if d["id"] in ids]
    assert len(found) == len(ids), f"No existen todos los días {ids}"
    return found


@given("la página")
def _():
    assert html()


@given("la lista de preparativos", target_fixture="checklist")
def _():
    return build.CHECKLIST


# ---------------------------------------------------------------- días de coche

@then("la primera parada es la recogida del coche")
def _(days):
    first = days[0]["stops"][0]
    assert first[0] == build.CAR_PICKUP, f"La primera parada debe ser la recogida del coche a las {build.CAR_PICKUP}, no «{first[1]}» ({first[0]})"


@then("no hay nada antes de esa hora")
def _(days):
    first, *rest = days[0]["stops"]
    check(f"«{s[1]}» ({s[0]}) es antes de recoger el coche" for s in rest if span(s)[0] <= span(first)[0])


@then("la última parada es la devolución del coche")
def _(days):
    last = days[0]["stops"][-1]
    assert last[0] == build.CAR_RETURN, f"La última parada debe ser la devolución del coche a las {build.CAR_RETURN}, no «{last[1]}» ({last[0]})"


@then("no hay nada después de esa hora")
def _(days):
    *rest, last = days[0]["stops"]
    check(f"«{s[1]}» ({s[0]}) es después de devolver el coche" for s in rest if span(s)[0] >= span(last)[0])


@then("los castillos, catedrales y museos son opcionales")
def _(days):
    check(f"{day}: «{s[1]}» es un interior y debe estar en OPTIONAL" for day, s in stops(days)
          if re.search(r"castillo|castle|catedral|museo", s[1], re.I) and s[1] not in build.OPTIONAL)


@then(parsers.parse('se visita "{name}"'))
def _(days, name):
    assert name in [s[1] for _, s in stops(days)], f"Falta la parada «{name}»"


@then(parsers.parse('"{name}" no es opcional'))
def _(name):
    assert name not in build.OPTIONAL, f"«{name}» no puede estar en OPTIONAL"


@then(parsers.parse('no se pasa por "{name}"'))
def _(days, name):
    check(f"{day}: «{s[1]}» pasa por {name}, que está descartado" for day, s in stops(days) if name in s[1])


@then("cada día explica qué recortar si se va justo")
def _(days):
    check(f'{d["id"]}: falta su texto en CUT' for d in days if not build.CUT.get(d["id"]))
    check(f"CUT tiene un día que no existe: {k}" for k in build.CUT if k not in {d["id"] for d in build.DAYS})


@then("todas las paradas marcadas como opcionales existen")
def _(days):
    names = {s[1] for _, s in stops(days)}
    check(f"OPTIONAL nombra una parada que no existe (¿se renombró?): {n}" for n in sorted(build.OPTIONAL - names))


# ---------------------------------------------------------------- horarios

@then("ninguna parada termina antes de empezar")
def _(days):
    check(f"{day}: «{s[1]}» termina antes de empezar ({s[0]})" for day, s in stops(days) if span(s)[1] < span(s)[0])


@then("ninguna parada empieza antes de que acabe la anterior")
def _(days):
    check(f'{d["id"]}: «{s[1]}» ({s[0]}) empieza antes de que acabe «{prev[1]}» ({prev[0]})'
          for d in days for prev, s in zip(d["stops"], d["stops"][1:]) if span(s)[0] < span(prev)[1])


# ---------------------------------------------------------------- google maps

@then("el enlace de cada parada busca ese lugar en Google Maps")
def _(days):
    for d in days:
        items = re.findall(r'<li class="stop[\s\S]*?</li>', day_html(d))
        assert len(items) == len(d["stops"]), f'{d["id"]}: la lista no tiene todas las paradas'
        for item, s in zip(items, d["stops"]):
            links = [urlparse(unescape(h)) for h in re.findall(r'<a class="gm" href="([^"]+)"', item)]
            found = [(u.netloc, u.path, parse_qs(u.query)) for u in links]
            expected = [("www.google.com", "/maps/search/", {"api": ["1"], "query": [s[5]]})] if s[5] else []
            assert found == expected, f'{d["id"]}: enlace de «{s[1]}» equivocado: {found}'


@then("los tramos pasan por todas las paradas, en orden y sin cortes")
def _(days):
    for d in days:
        expected = ([d["start"][0]] if d["start"] else []) + [s[5] for s in d["stops"] if s[5]] + ([d["end"][0]] if d["end"] else [])
        expected = [p for i, p in enumerate(expected) if i == 0 or p != expected[i - 1]]
        route = []
        for _href, _q, points in legs(d):
            assert not route or route[-1] == points[0], f'{d["id"]}: un tramo no empieza donde termina el anterior'
            route += points[1:] if route else points
        assert route == expected, f'{d["id"]}: los tramos no recorren las paradas en orden'


@then(parsers.re(r"los tramos son (?P<how>en coche|a pie)"))
def _(days, how):
    mode = {"en coche": "driving", "a pie": "walking"}[how]
    check(f'{d["id"]}: un tramo no es {how}: {href}' for d in days for href, q, _points in legs(d) if q.get("travelmode") != [mode])


@then(parsers.parse("ningún tramo tiene más de {limit:d} paradas intermedias"))
def _(days, limit):
    # Límite de Google Maps al abrir el enlace en el navegador del móvil.
    check(f'{d["id"]}: el tramo de {points[0]} a {points[-1]} tiene {len(points) - 2} paradas intermedias'
          for d in days for _href, _q, points in legs(d) if len(points) - 2 > limit)


@then(parsers.parse("ningún enlace de tramo pasa de {limit:d} caracteres"))
def _(days, limit):
    check(f'{d["id"]}: el enlace de {points[0]} a {points[-1]} tiene {len(href)} caracteres'
          for d in days for href, _q, points in legs(d) if len(href) > limit)


# ---------------------------------------------------------------- mapa

@then("todas las paradas y noches caen dentro de Escocia")
def _(days):
    points = [(f"{day}: {s[1]}", s[6]) for day, s in stops(days) if s[6]]
    points += [(f'{d["id"]}: {key}', d[key][2]) for d in days for key in ("start", "end") if d.get(key)]
    points += [(f'{d["id"]}: end_point', d["end_point"]) for d in days if d.get("end_point")]
    points += [(n["label"], (n["lat"], n["lon"])) for n in build.NIGHTS]
    check(f"{where}: {coord} cae fuera de Escocia. ¿Latitud y longitud cambiadas de orden o mal tecleadas?"
          for where, coord in points if not in_scotland(*coord))


@then("las líneas del recorrido también")
def _():
    # MapLibre espera GeoJSON, que va en (lon, lat), al revés que las coordenadas de build.py.
    check(f'{d["id"]}: la línea pasa por (lon {lon}, lat {lat}), fuera de Escocia'
          for d in build.map_data()["days"] for lon, lat in d["line"] if not in_scotland(lat, lon))


@then("cada número del mapa está en la lista, y al revés")
def _():
    in_map = {s["id"] for d in build.map_data()["days"] for s in d["stops"]}
    in_list = set(re.findall(r'data-stop="([^"]+)"', html()))
    assert in_map == in_list, f"Solo en el mapa: {sorted(in_map - in_list)}; solo en la lista: {sorted(in_list - in_map)}"


@then("las paradas con sitio en el mapa llevan los números 1, 2, 3… en la lista y en el mapa")
def _(days):
    in_map = {d["id"]: [(s["n"], s["name"]) for s in d["stops"]] for d in build.map_data()["days"]}
    for d in days:
        expected = list(enumerate([s[1] for s in d["stops"] if s[6]], 1))
        badges = re.findall(r'<button class="badge[^>]*>(\d+)</button>[\s\S]*?<h3>(.*?)</h3>', day_html(d))
        in_list = [(int(n), unescape(name)) for n, name in badges]
        assert in_list == expected, f'{d["id"]}: numeración equivocada en la lista: {in_list}'
        assert in_map[d["id"]] == expected, f'{d["id"]}: numeración equivocada en el mapa: {in_map[d["id"]]}'


@then("cada día tiene un color para el tema claro y otro para el oscuro")
def _(days):
    check(f'El color --{d["id"]} debe estar en los dos temas' for d in days if build.CSS.count(f'--{d["id"]}:#') != 2)


@then("las líneas del recorrido son continuas")
def _():
    assert "line-dasharray" not in build.JS, "El trazo discontinuo ya marca las paradas opcionales"


@then("el programa del mapa tiene una versión exacta")
def _():
    versions = re.findall(r"maplibre-gl@([^/]+)/", html())
    assert len(versions) == 2 and len(set(versions)) == 1, f"El programa y los estilos de MapLibre deben ir a la misma versión: {versions}"
    assert re.fullmatch(r"\d+\.\d+\.\d+", versions[0]), f"«{versions[0]}» no es una versión exacta: la página cambiaría sin pasar los tests"


@then("el mapa es de OpenFreeMap")
def _():
    assert "https://tiles.openfreemap.org/styles/" in html()


@then("no usa el servicio de mapas de Google")
def _():
    assert "maps.googleapis.com" not in html()


# ---------------------------------------------------------------- publicación

@then("la página guardada es igual a la que sale de los datos")
def _():
    saved = (ROOT / "index.html").read_text(encoding="utf-8")
    assert saved == html(), "index.html no coincide con build.py: ejecuta «python3 build.py» y sube el resultado"


@then("su código no tiene errores de escritura")
def _(tmp_path):
    if shutil.which("node") is None:
        if os.environ.get("CI"):
            pytest.fail("node no está instalado en la pipeline")
        pytest.skip("node no está instalado")
    scripts = re.findall(r"<script>([\s\S]*?)</script>", html())
    assert scripts, "No encuentro el script de la página"
    path = tmp_path / "pagina.js"
    path.write_text(scripts[-1], encoding="utf-8")
    r = subprocess.run(["node", "--check", str(path)], capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, "Error de sintaxis en el JavaScript de la página:\n" + r.stderr


@then("ninguna parada tiene datos de más ni de menos")
def _(days):
    for day, s in stops(days):
        assert len(s) == 7, f"{day}: la parada {s[1]} debe tener 7 campos"
        assert s[5] is None or isinstance(s[5], str), f"{day}: {s[1]}: la búsqueda de Google Maps debe ser texto o None"
        assert s[6] is None or len(s[6]) == 2, f"{day}: {s[1]}: las coordenadas deben ser (lat, lon)"


@then("no hay dos preparativos que compartan marca")
def _(checklist):
    keys = [k for k, _, _ in checklist]
    check(f"Clave repetida en CHECKLIST: {k}" for k in sorted(set(keys)) if keys.count(k) > 1)
