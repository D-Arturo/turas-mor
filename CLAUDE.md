# Turas mòr: instrucciones para Claude

- Esta página es la única versión que se mantiene del itinerario del viaje a Escocia (14–19 de enero de 2027). El documento de Claude anterior ya no se actualiza.
- Todo el contenido está en `build.py` (DAYS, CHECKLIST, TIPS, SOURCES). Edita los datos ahí y ejecuta `python3 build.py` para regenerar `index.html`; no edites `index.html` a mano.
- Cada parada lleva coordenadas (lat, lon); las paradas con coordenadas se numeran solas y el mismo número aparece en el mapa y en la lista.
- Mapa: MapLibre GL JS 5 (jsDelivr) con teselas de OpenFreeMap (estilo positron; dark en modo oscuro). Sin clave de API.
- Colores por día, validados con el script de la skill dataviz: d15 azul #257de0, d16 naranja #f47230, d17 aguamarina #00a888, d18 magenta #e24d8b. Si cambias o añades colores, vuelve a validar con `--pairs all`.
- El día 17 solo tiene la ruta del Wallace Monument (la opción A se descartó).
- Cada día tiene botones de ruta en Google Maps por tramos (máximo 3 paradas intermedias por enlace, límite del móvil).
- Antes de diseñar o cambiar la página o el mapa, carga las skills `frontend-design` y `dataviz`; revisa el resultado con capturas en ordenador (1440 px) y móvil (390 px).
- Actualiza `UPDATED` en `build.py` con la fecha de cada cambio.
- Trabajo directo sobre `main` (trunk-based), sin pull requests. Antes de cada push: `python3 build.py` y `python3 -m pytest -q`; no subas si algo falla.
- La pipeline (`.github/workflows/pipeline.yml`) ejecuta los tests en cada push y solo publica en GitHub Pages si pasan. Si falla, abre el aviso «Pipeline roto en main» y la página se queda en la última versión buena; arreglarlo es lo primero. Cuando vuelve a verde, cierra el aviso sola.
- Si añades un tipo de dato o una regla nueva al itinerario, añade también su test en `tests/test_build.py`.
- Publicado en https://d-arturo.github.io/turas-mor/ (GitHub Pages con origen «GitHub Actions»).
- Intención del viaje: en los días de coche (15, 16 y 17) se pasa, se mira y se sigue: miradores, pueblos y paradas cortas, no actividades largas ni rutas de senderismo. Los interiores (castillos) solo si merecen la pena, y siempre como opcionales; la excepción pedida es el Wallace Monument. No propongas actividades que consuman tiempo en esos días.
- Las paradas que se pueden saltar van en `OPTIONAL` (borde discontinuo y etiqueta "Si da tiempo") y cada día de coche tiene en `CUT` qué recortar primero.
