# Turas mòr

Itinerario de un viaje en grupo a Escocia (14–19 de enero de 2027), publicado en https://d-arturo.github.io/turas-mor/. Lo consultan varias personas, sobre todo desde el móvil y durante el viaje, a veces con poca cobertura.

## Intención del viaje

- En los días de coche (15, 16 y 17) se pasa, se mira y se sigue: miradores, pueblos y paradas cortas. En enero hay unas 7,5 horas de luz y 3–4 de conducción al día, así que cada actividad larga resta paisaje, que es el motivo del viaje. No propongas rutas de senderismo ni visitas largas esos días.
- Los interiores (castillos) solo si merecen la pena, y siempre marcados como opcionales, porque el grupo los decide sobre la marcha. La única excepción, pedida expresamente, es el Wallace Monument.
- El día 18 es en Edimburgo y a pie: ahí sí caben visitas.
- Decisiones ya tomadas que no hay que reabrir: el día 17 va por el Wallace Monument (se descartó la alternativa por Pitlochry) y el mapa usa OpenFreeMap, para no depender de una clave de API de Google.
- El documento de Claude «Escocia 14–19 enero 2027 · Itinerario» es una versión antigua que ya no se mantiene; esta página es la única fuente.

## Cómo trabajamos

- Trunk-based: se sube directo a `main`, sin pull requests. La red de seguridad es la pipeline, que solo publica si `bash scripts/check.sh` pasa. Si falla, la página se queda en la última versión buena y se abre el aviso «Pipeline roto en main»; arreglarlo va antes que cualquier otra cosa, porque mientras tanto los cambios no llegan a nadie.
- `index.html` sale de `python3 build.py`. No lo edites a mano: se pierde en el siguiente build y el test de sincronía falla.
- Si añades un tipo de dato o una regla nueva al itinerario, añade su test en `tests/test_build.py`. Como nadie revisa los cambios antes de subirlos, los tests son la única revisión.
- El repositorio y la página son públicos: no incluyas nombres de alojamientos, reservas ni datos personales.

## Diseño

- Los colores de los días se validaron con el script de la skill `dataviz` comparando todas las parejas (`--pairs all`), porque en el mapa conviven los cuatro días. Si cambias o añades un color, vuelve a validarlo así.
- Para cambios de diseño, usa las skills `frontend-design` y `dataviz`: las primeras versiones se hicieron sin ellas y el resultado fue pobre.

## Terminado significa

- `bash scripts/check.sh` en verde (el hook Stop lo comprueba antes de terminar).
- Si cambia algo visible, capturas revisadas en ordenador y móvil (skill `verify`).
- `UPDATED` en `build.py` con la fecha del cambio, push a `main` y la pipeline en verde.
