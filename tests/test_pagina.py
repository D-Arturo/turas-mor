"""Ejecuta specs/pagina.feature y specs/informacion.feature en un navegador, en ordenador y en móvil.

Sin red: MapLibre se sustituye por scripts/maplibre-stub.js, así que no se comprueba el dibujo del mapa
real (para eso, scripts/screenshots.py).
"""
import os
import re
from html import unescape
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
scenarios(str(ROOT / "specs" / "pagina.feature"), str(ROOT / "specs" / "informacion.feature"))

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
    ctx = browser.new_context(viewport={"width": screen[0], "height": screen[1]}, reduced_motion="reduce",
                              is_mobile=screen == SCREENS["movil"])
    ctx.set_default_timeout(5000)
    ctx.set_default_navigation_timeout(15000)  # abrir la página tarda más si la máquina va cargada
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


def plain(text):
    return " ".join(unescape(re.sub(r"<[^>]+>", "", text)).split())


def reads(locator, *pieces):
    """Comprueba que el texto visible contiene esas piezas, en ese orden."""
    text, pos = plain(locator.inner_text()), 0
    for piece in map(plain, pieces):
        found = text.find(piece, pos)
        assert found >= 0, f"No se lee «{piece}» en su sitio. Se ve: {text}"
        pos = found + len(piece)


# Trozos de texto que no se pueden leer: ocultos, transparentes, recortados, fuera de la pantalla o tapados por otra cosa.
UNREADABLE = """root => {
  const bad = [], walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const node = walker.currentNode, el = node.parentElement;
    if (!node.data.trim()) continue;
    el.scrollIntoView({block: 'center'});
    const range = document.createRange(); range.selectNodeContents(node);
    const rects = [...range.getClientRects()].filter(r => r.width > 1 && r.height > 1);
    const seen = r => { const hit = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); return hit && el.contains(hit); };
    if (!rects.length || !el.checkVisibility({opacityProperty: true, visibilityProperty: true}) || !seen(rects[0]) || !seen(rects[rects.length - 1]))
      bad.push(node.data.trim().slice(0, 60));
  }
  return bad;
}"""


# Paradas con el borde discontinuo, a partir de su número en la lista o en el mapa.
DASHED = "els => els.filter(e => getComputedStyle(e).borderTopStyle === 'dashed').map(e => e.%s)"


def optional_ids():
    return sorted(s["id"] for d in build.map_data()["days"] for s in d["stops"] if s["name"] in build.OPTIONAL)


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


@when("lo desmarco")
def _(page):
    page.locator(".check input").first.uncheck()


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


@then("no hay ninguno marcado")
def _(page):
    expect(page.locator(".check input:checked")).to_have_count(0)


@then("al pulsar el número de cualquier parada, el mapa va a ella", target_fixture="cards")
def _(page):
    """Devuelve las fichas que se ven después de cada pulsación, para el paso siguiente."""
    cards = []
    for d in build.map_data()["days"]:
        open_tab(page, d["id"])
        badges = panel(page, d["id"]).locator("button.badge")
        expect(badges).to_have_text([str(s["n"]) for s in d["stops"]])
        for i, s in enumerate(d["stops"]):
            badges.nth(i).click()
            assert page.evaluate("__center") == [s["lon"], s["lat"]], f"El número de «{s['name']}» no lleva a su sitio en el mapa"
            shown = page.locator(".maplibregl-popup-content:visible")
            cards.append((s, shown.all_inner_texts(), shown.locator("a").evaluate_all("els => els.map(a => a.href)")))
    return cards


@then("muestra solo su ficha, con el nombre, la hora y el enlace a Google Maps")
def _(cards):
    for s, texts, links in cards:
        assert len(texts) == 1, f"«{s['name']}»: debe verse una ficha y se ven {len(texts)}"
        assert s["name"] in texts[0] and s["time"] in texts[0], f"«{s['name']}»: a la ficha le falta el nombre o la hora: {texts[0]}"
        assert links == ([s["url"]] if s["url"] else []), f"«{s['name']}»: enlace de la ficha equivocado: {links}"


@then("el mapa tiene todas las paradas del viaje")
def _(page):
    expect(page.locator("#map .mk")).to_have_count(sum(len(d["stops"]) for d in build.map_data()["days"]))


@then("se avisa de que no hay mapa")
def _(page):
    expect(page.locator("#map-msg")).to_be_visible()


@then("ninguna pestaña es más ancha que la pantalla")
def _(page, screen):
    assert page.evaluate("innerWidth") == screen[0], "La página no se adapta al ancho del móvil"
    for tab in TABS:
        open_tab(page, tab)
        extra = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        assert extra <= 0, f"{tab}: el contenido se sale {extra} px por la derecha"


# ---------------------------------------------------------------- información a la vista

@then("en cada pestaña se puede leer todo el texto")
def _(page):
    for tab in TABS:
        open_tab(page, tab)
        hidden = panel(page, tab).evaluate(UNREADABLE)
        assert not hidden, f"{tab}: hay texto que no se puede leer: {hidden}"


@then("cada parada muestra su hora, su nombre, qué es, por qué parar y sus notas")
def _(page):
    for d in build.DAYS:
        open_tab(page, d["id"])
        for i, (time, name, desc, why, notes, *_) in enumerate(d["stops"]):
            reads(panel(page, d["id"]).locator(".stop").nth(i), time, name, desc or "", f"Por qué parar. {why}" if why else "", notes or "")


@then("cada parada que se busca en Google Maps muestra su enlace")
def _(page):
    for d in build.DAYS:
        open_tab(page, d["id"])
        for i, s in enumerate(d["stops"]):
            link = panel(page, d["id"]).locator(".stop").nth(i).get_by_role("link", name="Abrir en Google Maps")
            expect(link).to_have_count(1 if s[5] else 0)


@then("cada día muestra su ruta, la noche, el coche, la luz y una introducción")
def _(page):
    for d in build.DAYS:
        open_tab(page, d["id"])
        reads(panel(page, d["id"]), d["date"], d["route"], f"Noche {d['night']}", f"Coche {d['drive']}", f"Luz {d['light']}", d["intro"])


@then("cada día muestra de dónde a dónde va cada tramo de Google Maps")
def _(page):
    for d in build.DAYS:
        open_tab(page, d["id"])
        reads(panel(page, d["id"]), *(f"Tramo {n} {a} a {b}" for n, (_, a, b, _) in enumerate(build.legs(d), 1)))


@then("los días con una alternativa la muestran al final")
def _(page):
    for d in build.DAYS:
        if d.get("after"):
            open_tab(page, d["id"])
            reads(panel(page, d["id"]), d["stops"][-1][1], d["after"])


@then("el resumen muestra de cada día lo más destacado, la noche y el coche")
def _(page):
    reads(panel(page, "resumen"), *(p for d in build.DAYS for p in (d["tab"], d["highlights"], f"Noche en {d['night']}", f"Coche: {d['drive']}")))


@then("el resumen dice a qué hora se recoge y se devuelve el coche")
def _(page):
    reads(panel(page, "resumen"), f"Se recoge el 15 a las {build.CAR_PICKUP}", f"se devuelve allí el 17 a las {build.CAR_RETURN}")


@then("los preparativos muestran cada tarea con su explicación")
def _(page):
    open_tab(page, "preparativos")
    reads(panel(page, "preparativos"), *(p for _, task, detail in build.CHECKLIST for p in (task, detail)))


@then("muestran todos los consejos")
def _(page):
    reads(panel(page, "preparativos"), *(f"{title} {text}" for title, text in build.TIPS))


@then("muestran todas las fuentes con su enlace")
def _(page):
    for title, url in build.SOURCES:
        link = panel(page, "preparativos").get_by_role("link", name=title, exact=True)
        expect(link).to_be_visible()
        expect(link).to_have_attribute("href", url)


@then("en cada pestaña se ve la fecha de actualización")
def _(page):
    for tab in TABS:
        open_tab(page, tab)
        expect(page.get_by_text(f"Actualizado el {build.UPDATED}")).to_be_visible()


@then("en la lista solo las paradas opcionales tienen el borde discontinuo")
def _(page):
    assert sorted(page.locator("button.badge").evaluate_all(DASHED % "dataset.stop")) == optional_ids()


@then("en el mapa también")
def _(page):
    expect(page.locator("#map .mk").first).to_be_visible()
    dashed = page.locator("#map .mk").evaluate_all(DASHED % "ariaLabel")
    expected = [f"{d['label']}, parada {s['n']}: {s['name']}" for d in build.map_data()["days"] for s in d["stops"] if s["name"] in build.OPTIONAL]
    assert sorted(dashed) == sorted(expected)


@then("la leyenda explica ese borde")
def _(page):
    expect(page.locator(".legend li", has_text="Si da tiempo")).to_be_visible()
    assert page.locator(".legend .ring").evaluate_all(DASHED % "parentElement.innerText.trim()") == ["Si da tiempo"]
