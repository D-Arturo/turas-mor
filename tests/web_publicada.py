"""Ejecuta specs/web_publicada.feature contra la web real. Necesita Internet.

No empieza por test_ para que scripts/check.sh no lo ejecute: solo tiene sentido después de publicar.
Uso: python3 -m pytest tests/web_publicada.py
"""
import time
from pathlib import Path
from urllib.request import Request, urlopen

import pytest
from playwright.sync_api import Error, expect, sync_playwright
from pytest_bdd import given, scenarios, then

import build

ROOT = Path(__file__).resolve().parent.parent
scenarios(str(ROOT / "specs" / "web_publicada.feature"))

URL = "https://d-arturo.github.io/turas-mor/"
SCREENS = {"ordenador": (1440, 900), "movil": (390, 844)}
STOPS = sum(len(d["stops"]) for d in build.map_data()["days"])


@then("la web publicada es igual a la página probada")
def _():
    expected = (ROOT / "index.html").read_text(encoding="utf-8")
    for _ in range(12):  # hasta 2 minutos: la versión nueva puede tardar en llegar a todos los servidores
        request = Request(f"{URL}?t={time.time()}", headers={"Cache-Control": "no-cache"})
        try:
            if urlopen(request, timeout=20).read().decode("utf-8").replace("\r\n", "\n") == expected:
                return
        except OSError as e:
            print(e)
        time.sleep(10)
    pytest.fail("La web publicada no es la página que pasó los tests")


@pytest.fixture(params=SCREENS, autouse=True)
def screen(request):
    """autouse: así cada escenario se repite en las dos pantallas."""
    return SCREENS[request.param]


@pytest.fixture
def page(screen):
    width, height = screen
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser.new_page(viewport={"width": width, "height": height}, is_mobile=screen == SCREENS["movil"])
        browser.close()


@given("que abro la web publicada")
def _(page):
    page.goto(URL)


@then("se dibuja el mapa con todas las paradas del viaje")
def _(page):
    for attempt in range(3):  # el mapa depende de servicios ajenos: un fallo suelto no es un aviso
        try:
            # Las paradas solo se añaden cuando MapLibre termina de cargar el mapa.
            expect(page.locator("#map .mk")).to_have_count(STOPS, timeout=30000)
            expect(page.locator("#map canvas")).to_be_visible()
            expect(page.locator("#map-msg")).to_be_hidden()
            return
        except (AssertionError, Error):
            if attempt == 2:
                raise
            page.reload()
