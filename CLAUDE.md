# Turas mòr

Itinerario de un viaje en grupo a Escocia (14–19 de enero de 2027), publicado en https://d-arturo.github.io/turas-mor/. Lo consultan varias personas, en ordenador y en móvil, también durante el viaje y a veces con poca cobertura.

## Intención del viaje

- En los días de coche (15, 16 y 17) se pasa, se mira y se sigue: miradores, pueblos y paradas cortas. En enero hay unas 7,5 horas de luz y 3–4 de conducción al día, así que cada actividad larga resta paisaje, que es el motivo del viaje. Por eso no encajan rutas de senderismo ni visitas largas.
- Los interiores (castillos) de esos días son opcionales, porque el grupo los decide sobre la marcha. La única excepción, pedida expresamente, es el Wallace Monument.
- El día 18 es en Edimburgo y a pie: ahí sí caben visitas.
- Decisiones cerradas: el día 17 va por el Wallace Monument (se descartó Pitlochry) y el mapa usa OpenFreeMap, para no depender de una clave de API de Google.
- El documento de Claude «Escocia 14–19 enero 2027 · Itinerario» es una versión antigua que ya no se mantiene; esta página es la única fuente.

## Cómo trabajamos

- Se sube directo a `main`, sin pull requests. Como nadie revisa los cambios, los tests son la única revisión: cada regla nueva se escribe como escenario en `specs/`, en palabras que entienda cualquiera del grupo, y su ejecución va aparte, en `tests/`.
- `bash scripts/check.sh` ejecuta todos los tests. Un cambio está terminado cuando está en `main` y la pipeline en verde; si se rompe, arreglarla va primero, porque mientras tanto nada llega al grupo.
- Si cambia el itinerario, actualiza `UPDATED` en `build.py`: es la fecha que ve el grupo.
- El repositorio y la página son públicos: no incluyas nombres de alojamientos, reservas ni datos personales.
- Los colores de los días se validan con el script de la skill `dataviz` y `--pairs all`, porque en el mapa conviven los cuatro días.
