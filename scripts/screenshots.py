"""Capturas de la página en ordenador (1440 px) y móvil (390 px), una por pestaña.

Uso:  python3 scripts/screenshots.py            # con el mapa real (necesita Internet)
      python3 scripts/screenshots.py --sin-red  # sin Internet: MapLibre se sustituye por un stub y el mapa sale vacío
Requisitos: python3 -m pip install playwright && python3 -m playwright install chromium
Deja las imágenes en screenshots/ y sale con 1 si la página da errores de JavaScript.
"""
import os
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "screenshots")
OFFLINE = "--sin-red" in sys.argv
TABS = ["resumen", "d15", "d16", "d17", "d18", "preparativos"]


def main():
    os.makedirs(OUT, exist_ok=True)
    stub = open(os.path.join(ROOT, "scripts", "maplibre-stub.js"), encoding="utf-8").read()
    errors = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, w, h in [("ordenador", 1440, 900), ("movil", 390, 844)]:
            page = browser.new_page(viewport={"width": w, "height": h})
            page.on("pageerror", lambda e, n=name: errors.append(f"{n}: {e}"))
            if OFFLINE:
                page.route("**/maplibre-gl.js", lambda r: r.fulfill(body=stub, content_type="application/javascript"))
                page.route("**/maplibre-gl.css", lambda r: r.fulfill(body="", content_type="text/css"))
                page.route("**/fonts.*/**", lambda r: r.abort())
            page.goto("file://" + os.path.join(ROOT, "index.html"))
            page.wait_for_timeout(500 if OFFLINE else 3000)
            for tab in TABS:
                page.click(f'a.tab[data-tab="{tab}"]')
                page.wait_for_timeout(300 if OFFLINE else 1500)
                page.screenshot(path=os.path.join(OUT, f"{name}-{tab}.png"), full_page=(name == "movil"))
            page.close()
        browser.close()
    print(f"Capturas en {OUT}")
    if errors:
        print("Errores de JavaScript:\n" + "\n".join(errors), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
