"""Tests del itinerario: detectan los errores que de verdad pueden romper la página.

Ejecutar en local antes de subir:  python3 -m pytest -q
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import urlparse, parse_qs

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build  # noqa: E402

HTML = build.build()
DRIVING_DAYS = {"d15", "d16", "d17"}

# Escocia continental, con margen.
LAT_MIN, LAT_MAX = 55.5, 58.8
LON_MIN, LON_MAX = -6.5, -1.5


def all_points():
    for d in build.DAYS:
        for s in d["stops"]:
            if s[6]:
                yield f'{d["id"]}: {s[1]}', s[6]
        for key in ("start", "end"):
            if d.get(key):
                yield f'{d["id"]}: {key}', d[key][2]
    for n in build.NIGHTS:
        yield n["label"], (n["lat"], n["lon"])


@pytest.mark.parametrize("where,coord", list(all_points()))
def test_coordenadas_dentro_de_escocia(where, coord):
    lat, lon = coord
    assert LAT_MIN <= lat <= LAT_MAX and LON_MIN <= lon <= LON_MAX, (
        f"{where}: ({lat}, {lon}) cae fuera de Escocia. ¿Latitud y longitud cambiadas de orden o mal tecleadas?")


@pytest.mark.parametrize("d", build.DAYS, ids=lambda d: d["id"])
def test_paradas_bien_formadas(d):
    for s in d["stops"]:
        assert len(s) == 7, f'{d["id"]}: la parada {s[1] if len(s) > 1 else s} debe tener 7 campos'
        assert s[5] is None or isinstance(s[5], str), f'{d["id"]}: {s[1]}: la búsqueda de Google Maps debe ser texto o None'
        assert s[6] is None or len(s[6]) == 2, f'{d["id"]}: {s[1]}: las coordenadas deben ser (lat, lon)'


def first_minutes(time_text):
    m = re.search(r"(\d{1,2}):(\d{2})", time_text)
    assert m, f"No encuentro una hora en «{time_text}»"
    return int(m.group(1)) * 60 + int(m.group(2))


@pytest.mark.parametrize("d", build.DAYS, ids=lambda d: d["id"])
def test_horas_en_orden(d):
    times = [(s[1], first_minutes(s[0])) for s in d["stops"]]
    for (prev_name, prev), (name, cur) in zip(times, times[1:]):
        assert cur >= prev, f'{d["id"]}: «{name}» empieza antes que «{prev_name}», la parada anterior'


def test_dia_15_empieza_con_la_recogida_del_coche():
    d15 = next(d for d in build.DAYS if d["id"] == "d15")
    pickup = first_minutes(build.CAR_PICKUP)
    first = d15["stops"][0]
    assert first[0] == build.CAR_PICKUP, f'd15: la primera parada debe ser la recogida del coche a las {build.CAR_PICKUP}, no «{first[0]}»'
    for s in d15["stops"][1:]:
        assert first_minutes(s[0]) > pickup, f'd15: «{s[1]}» ({s[0]}) es antes de recoger el coche ({build.CAR_PICKUP})'


def test_paradas_opcionales_existen():
    names = {s[1] for d in build.DAYS for s in d["stops"]}
    missing = build.OPTIONAL - names
    assert not missing, f"OPTIONAL nombra paradas que no existen (¿se renombraron?): {sorted(missing)}"


def test_dias_de_coche_tienen_que_recortar():
    ids = {d["id"] for d in build.DAYS}
    assert DRIVING_DAYS <= set(build.CUT), f"Falta el texto «Si vais justos» en: {sorted(DRIVING_DAYS - set(build.CUT))}"
    assert set(build.CUT) <= ids, f"CUT tiene días que no existen: {sorted(set(build.CUT) - ids)}"


@pytest.mark.parametrize("d", build.DAYS, ids=lambda d: d["id"])
def test_tramos_de_google_maps(d):
    legs = build.legs(d)
    assert legs, f'{d["id"]}: no hay tramos de Google Maps'
    for url, a, b, k in legs:
        q = parse_qs(urlparse(url).query)
        assert q.get("api") == ["1"], f'{d["id"]}: el tramo {a} a {b} no lleva api=1'
        assert k <= 3, f'{d["id"]}: el tramo {a} a {b} tiene {k} paradas intermedias (máximo 3 en el móvil)'
        assert len(url) <= 2048, f'{d["id"]}: el enlace del tramo {a} a {b} supera los 2.048 caracteres'
        assert q.get("origin") and q.get("destination"), f'{d["id"]}: al tramo {a} a {b} le falta origen o destino'


def test_numeros_del_mapa_y_de_la_lista_coinciden():
    in_map = {s["id"] for day in build.map_data()["days"] for s in day["stops"]}
    in_list = set(re.findall(r'data-stop="([^"]+)"', HTML))
    assert in_map == in_list, f"Solo en el mapa: {sorted(in_map - in_list)}; solo en la lista: {sorted(in_list - in_map)}"


def test_cada_pestana_tiene_su_panel():
    markup = re.sub(r"<script>[\s\S]*?</script>", "", HTML)
    tabs = set(re.findall(r'data-tab="([^"]+)"', markup))
    panels = set(re.findall(r'data-panel="([^"]+)"', markup))
    assert tabs == panels, f"Pestañas sin panel: {sorted(tabs - panels)}; paneles sin pestaña: {sorted(panels - tabs)}"


def test_cada_dia_tiene_su_color():
    for d in build.DAYS:
        assert f'--{d["id"]}:' in build.CSS, f'Falta el color --{d["id"]} en el CSS'


@pytest.mark.skipif(shutil.which("node") is None, reason="node no está instalado")
def test_javascript_sin_errores_de_sintaxis():
    scripts = re.findall(r"<script>([\s\S]*?)</script>", HTML)
    assert scripts, "No encuentro el script de la página"
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as fh:
        fh.write(scripts[-1])
        path = fh.name
    try:
        r = subprocess.run(["node", "--check", path], capture_output=True, text=True)
        assert r.returncode == 0, "Error de sintaxis en el JavaScript de la página:\n" + r.stderr
    finally:
        os.unlink(path)


@pytest.mark.skipif(not os.path.exists(os.path.join(ROOT, "index.html")), reason="index.html no está en el repositorio")
def test_index_html_al_dia():
    with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as fh:
        assert fh.read() == HTML, "index.html no coincide con build.py: ejecuta «python3 build.py» y sube el resultado"


def test_lineas_del_mapa_continuas():
    # En el mapa, el borde discontinuo significa «si da tiempo»; las líneas de los días no pueden usarlo.
    assert "line-dasharray" not in build.JS, "Las líneas del recorrido deben ser continuas: el discontinuo ya marca las paradas opcionales"


def test_dia_17_termina_con_la_devolucion_del_coche():
    d17 = next(d for d in build.DAYS if d["id"] == "d17")
    last = d17["stops"][-1]
    assert last[0] == build.CAR_RETURN, f'd17: la última parada debe ser la devolución del coche a las {build.CAR_RETURN}, no «{last[0]}»'
    ret = first_minutes(build.CAR_RETURN)
    for s in d17["stops"][:-1]:
        assert first_minutes(s[0]) < ret, f'd17: «{s[1]}» ({s[0]}) es después de devolver el coche ({build.CAR_RETURN})'
