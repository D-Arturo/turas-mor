# language: es
Característica: Uso de la página
  Se abre la página en un navegador y se usa como la usa el grupo.
  Cada escenario se comprueba dos veces, en ordenador y en móvil, y la página no puede dar ningún error.

  Escenario: Cada pestaña muestra lo suyo
    Dado que abro la página
    Entonces se ve solo el resumen
    Y al abrir cada pestaña se ve solo su contenido

  Escenario: Cada día muestra su plan
    Dado que abro la página
    Entonces cada día muestra todas sus paradas
    Y las paradas opcionales llevan la etiqueta «Si da tiempo»
    Y los días de coche dicen qué recortar si se va justo

  Escenario: Compartir el enlace de un día
    Dado que abro el enlace al día 16
    Entonces se ve solo el día 16

  Escenario: Ir a un día desde el resumen
    Dado que abro la página
    Entonces cada día del resumen lleva a su pestaña

  Escenario: Los preparativos marcados se recuerdan
    Dado que abro los preparativos
    Cuando marco el primero
    Y vuelvo a cargar la página
    Entonces solo el primero sigue marcado

  Escenario: Los preparativos se pueden desmarcar
    Dado que abro los preparativos
    Cuando marco el primero
    Y lo desmarco
    Y vuelvo a cargar la página
    Entonces no hay ninguno marcado

  Escenario: Ver una parada en el mapa
    Dado que abro la página
    Entonces el mapa tiene todas las paradas del viaje
    Y al pulsar el número de cualquier parada, el mapa va a ella
    Y muestra solo su ficha, con el nombre, la hora y el enlace a Google Maps

  Escenario: Sin cobertura para cargar el mapa
    Dado que el mapa no se puede cargar
    Y que abro la página
    Entonces se avisa de que no hay mapa
    Y al abrir cada pestaña se ve solo su contenido

  Escenario: Nada se sale de la pantalla
    Dado que abro la página
    Entonces ninguna pestaña es más ancha que la pantalla
