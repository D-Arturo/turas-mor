"""Tests de aceptación: la página publicada, abierta en un navegador como la usa el grupo.

Cada test se repite en ordenador y en móvil. Sin red: MapLibre se sustituye por scripts/maplibre-stub.js,
así que no comprueban el dibujo del mapa real (para eso, scripts/screenshots.py).
"""
import os
from pathlib import Path

import pytest

import build

try:
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    if os.environ.get("CI"):
        raise  # en la pipeline no se pueden saltar
    pytest.skip("playwright no está instalado: la página no se prueba en el navegador", allow_module_level=True)

ROOT = Path(__file__).resolve().parent.parent
URL = (ROOT / "index.html").as_uri()
STUB = (ROOT / "scripts" / "maplibre-stub.js").read_text(encoding="utf-8")
SIZES = {"ordenador": (1440, 900), "movil": (390, 844)}
TABS = ["resumen"] + [d["id"] for d in build.DAYS] + ["preparativos"]


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()


@pytest.fixture(params=SIZES, ids=str)
def context(request, browser):
    w, h = SIZES[request.param]
    ctx = browser.new_context(viewport={"width": w, "height": h}, reduced_motion="reduce")
    ctx.set_default_timeout(5000)
    ctx.route("http*://**", lambda r: r.abort())
    ctx.route("**/maplibre-gl.js", lambda r: r.fulfill(body=STUB, content_type="application/javascript"))
    yield ctx
    ctx.close()


@pytest.fixture
def page(context):
    p = context.new_page()
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    yield p
    assert not errors, f"Errores de JavaScript en la página: {errors}"


def open_tab(page, tab):
    page.click(f'a.tab[data-tab="{tab}"]')


def assert_only_panel(page, tab):
    expect(page.locator(".panel:visible")).to_have_count(1)
    expect(page.locator(f'[data-panel="{tab}"]')).to_be_visible()


def test_cada_pestana_muestra_solo_su_contenido(page):
    page.goto(URL)
    assert_only_panel(page, "resumen")
    for tab in TABS:
        open_tab(page, tab)
        assert_only_panel(page, tab)


def test_cada_dia_muestra_sus_paradas_y_que_recortar(page):
    page.goto(URL)
    for d in build.DAYS:
        open_tab(page, d["id"])
        panel = page.locator(f'[data-panel="{d["id"]}"]')
        expect(panel.locator(".stop h3")).to_have_text([s[1] for s in d["stops"]])
        optional = [s[1] for s in d["stops"] if s[1] in build.OPTIONAL]
        expect(panel.locator(".stop", has=page.locator(".tag", has_text="Si da tiempo")).locator("h3")).to_have_text(optional)
        if d["id"] in build.CUT:
            expect(panel.get_by_text(build.CUT[d["id"]])).to_be_visible()


def test_el_enlace_a_un_dia_abre_ese_dia(page):
    page.goto(URL + "#d16")
    assert_only_panel(page, "d16")


def test_el_resumen_lleva_a_cada_dia(page):
    page.goto(URL)
    for d in build.DAYS:
        open_tab(page, "resumen")
        page.click(f'.overview [data-go="{d["id"]}"]')
        assert_only_panel(page, d["id"])


def test_los_preparativos_marcados_se_recuerdan(page):
    page.goto(URL + "#preparativos")
    boxes = page.locator(".check input")
    boxes.first.check()
    page.reload()
    expect(boxes.first).to_be_checked()
    expect(page.locator(".check input:checked")).to_have_count(1)


def test_el_numero_de_una_parada_la_abre_en_el_mapa(page):
    page.goto(URL + "#d15")
    stops = sum(len(d["stops"]) for d in build.map_data()["days"])
    expect(page.locator("#map .mk")).to_have_count(stops)
    page.click('.badge[data-stop="d15-1"]')
    assert page.evaluate("__calls.includes('fly') && __calls.includes('popup')"), "Pulsar el número no lleva al mapa"


def test_sin_mapa_se_avisa_y_el_itinerario_funciona(context, page):
    context.route("**/maplibre-gl.js", lambda r: r.abort())
    page.goto(URL)
    expect(page.locator("#map-msg")).to_be_visible()
    open_tab(page, "d16")
    assert_only_panel(page, "d16")


def test_nada_se_sale_del_ancho_de_la_pantalla(page):
    page.goto(URL)
    for tab in TABS:
        open_tab(page, tab)
        extra = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        assert extra <= 0, f"{tab}: el contenido se sale {extra} px por la derecha"
