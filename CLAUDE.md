# Turas mòr: instrucciones para Claude

- Esta página es la única versión que se mantiene del itinerario del viaje a Escocia (14–19 de enero de 2027). El documento de Claude anterior ya no se actualiza.
- Todo el contenido está en `build.py` (DAYS, CHECKLIST, TIPS, SOURCES y el mapa). Edita los datos ahí y ejecuta `python3 build.py` para regenerar `index.html`; no edites `index.html` a mano.
- Mantén los colores por día (d15 azul, d16 naranja, d17 verde, d17b rosa, d18 dorado) y que los números del mapa coincidan con los de las paradas.
- Antes de diseñar o cambiar el mapa, carga las skills `frontend-design` y `dataviz`; revisa el resultado con capturas en ordenador y móvil.
- Actualiza `UPDATED` en `build.py` con la fecha de cada cambio.
- Publicado en https://d-arturo.github.io/turas-mor/ con GitHub Pages desde `main`.
- Cada día tiene botones de ruta en Google Maps por tramos (máximo 3 paradas intermedias por enlace, límite del móvil). `build.py` también genera `kml/*.kml` para importar en Google My Maps; las coordenadas están en `COORDS`.
