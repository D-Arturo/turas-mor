# language: es
Característica: Web publicada
  Después de publicar, se abre la web de verdad, con Internet y el mapa real, en ordenador y en móvil.

  Escenario: El grupo ve la última versión
    Entonces la web publicada es igual a la página probada

  Escenario: El mapa real funciona
    Dado que abro la web publicada
    Entonces se dibuja el mapa con todas las paradas del viaje
