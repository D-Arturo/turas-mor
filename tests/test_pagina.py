"""Ejecuta specs/pagina.feature en un navegador, en ordenador y en móvil.

Sin red: MapLibre se sustituye por scripts/maplibre-stub.js, así que no se comprueba el dibujo del mapa
real (para eso, scripts/screenshots.py).
"""
import os
from pathlib import Path

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

import build

try:
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    if os.environ.get("CI"):
        raise  # en la pipeline no se pueden saltar
    pytest.skip("playwright no está instalado: la página no se prueba en el navegador", allow_module_level=True)

ROOT = Path(__file__).resolve().parent.parent
scenarios(str(ROOT / "specs" / "pagina.feature"))

URL = (ROOT / "index.html").as_uri()
STUB = (ROOT / "scripts" / "maplibre-stub.js").read_text(encoding="utf-8")
SCREENS = {"ordenador": (1440, 900), "movil": (390, 844)}
TABS = ["resumen"] + [d["id"] for d in build.DAYS] + ["preparativos"]


# ---------------------------------------------------------------- navegador

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()


@pytest.fixture(params=SCREENS, autouse=True)
def screen(request):
    """autouse: así cada escenario se repite en las dos pantallas."""
    return SCREENS[request.param]


@pytest.fixture
def context(browser, screen):
    ctx = browser.new_context(viewport={"width": screen[0], "height": screen[1]}, reduced_motion="reduce")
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


def panel(page, tab):
    return page.locator(f'[data-panel="{tab}"]')


def only_panel(page, tab):
    expect(page.locator(".panel:visible")).to_have_count(1)
    expect(panel(page, tab)).to_be_visible()


# ---------------------------------------------------------------- dado

@given("que el mapa no se puede cargar")
def _(context):
    context.route("**/maplibre-gl.js", lambda r: r.abort())


@given("que abro la página")
def _(page):
    page.goto(URL)


@given(parsers.parse("que abro el enlace al día {n:d}"))
def _(page, n):
    page.goto(f"{URL}#d{n}")


@given("que abro los preparativos")
def _(page):
    page.goto(URL + "#preparativos")


# ---------------------------------------------------------------- cuando

@when("marco el primero")
def _(page):
    page.locator(".check input").first.check()


@when("vuelvo a cargar la página")
def _(page):
    page.reload()


@when("pulso el número de la primera parada")
def _(page):
    page.locator(".panel:visible .badge[data-stop]").first.click()


# ---------------------------------------------------------------- entonces

@then("se ve solo el resumen")
def _(page):
    only_panel(page, "resumen")


@then(parsers.parse("se ve solo el día {n:d}"))
def _(page, n):
    only_panel(page, f"d{n}")


@then("al abrir cada pestaña se ve solo su contenido")
def _(page):
    ids = page.evaluate("['tab', 'panel'].map(k => [...document.querySelectorAll(`[data-${k}]`)].map(e => e.dataset[k]))")
    assert ids == [TABS, TABS], f"Pestañas y contenidos no coinciden: {ids}"
    for tab in TABS:
        open_tab(page, tab)
        only_panel(page, tab)


@then("cada día muestra todas sus paradas")
def _(page):
    for d in build.DAYS:
        open_tab(page, d["id"])
        names = panel(page, d["id"]).locator(".stop h3")
        expect(names).to_have_text([s[1] for s in d["stops"]])
        expect(names.last).to_be_visible()


@then("las paradas opcionales llevan la etiqueta «Si da tiempo»")
def _(page):
    for d in build.DAYS:
        tagged = panel(page, d["id"]).locator(".stop", has=page.locator(".tag", has_text="Si da tiempo"))
        expect(tagged.locator("h3")).to_have_text([s[1] for s in d["stops"] if s[1] in build.OPTIONAL])


@then("los días de coche dicen qué recortar si se va justo")
def _(page):
    for day, text in build.CUT.items():
        open_tab(page, day)
        expect(panel(page, day).get_by_text(text)).to_be_visible()


@then("cada día del resumen lleva a su pestaña")
def _(page):
    for d in build.DAYS:
        open_tab(page, "resumen")
        page.click(f'.overview [data-go="{d["id"]}"]')
        only_panel(page, d["id"])


@then("solo el primero sigue marcado")
def _(page):
    expect(page.locator(".check input").first).to_be_checked()
    expect(page.locator(".check input:checked")).to_have_count(1)


@then("el mapa va a esa parada y muestra su ficha")
def _(page):
    calls = page.evaluate("__calls")
    assert "fly" in calls and "popup" in calls, f"Pulsar el número no lleva al mapa: {calls}"


@then("el mapa tiene todas las paradas del viaje")
def _(page):
    expect(page.locator("#map .mk")).to_have_count(sum(len(d["stops"]) for d in build.map_data()["days"]))


@then("se avisa de que no hay mapa")
def _(page):
    expect(page.locator("#map-msg")).to_be_visible()


@then("ninguna pestaña es más ancha que la pantalla")
def _(page):
    for tab in TABS:
        open_tab(page, tab)
        extra = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        assert extra <= 0, f"{tab}: el contenido se sale {extra} px por la derecha"
