# language: es
Característica: Días de coche
  Los días 15, 16 y 17 se pasa, se mira y se sigue: el motivo del viaje es el paisaje.

  Regla: El coche marca el principio y el final de la ruta

    Escenario: El día 15 empieza recogiendo el coche
      Dado el día 15
      Entonces la primera parada es la recogida del coche
      Y no hay nada antes de esa hora

    Escenario: El día 17 termina devolviendo el coche
      Dado el día 17
      Entonces la última parada es la devolución del coche
      Y no hay nada después de esa hora

  Regla: Los interiores los decide el grupo sobre la marcha

    Escenario: Las visitas a interiores se pueden saltar
      Dados los días 15, 16 y 17
      Entonces los castillos, catedrales y museos son opcionales

    Escenario: El Wallace Monument es la única excepción
      Dado el día 17
      Entonces se visita "National Wallace Monument"
      Y "National Wallace Monument" no es opcional
      Y no se pasa por "Pitlochry"

  Regla: Si el grupo va justo de tiempo, sabe qué recortar

    Escenario: Cada día de coche dice qué saltarse
      Dados los días 15, 16 y 17
      Entonces cada día explica qué recortar si se va justo

    Escenario: Las paradas opcionales son paradas del viaje
      Dados todos los días
      Entonces todas las paradas marcadas como opcionales existen
