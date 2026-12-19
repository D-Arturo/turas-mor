# language: es
Característica: Información a la vista
  Todo lo que el grupo necesita se puede leer en la pantalla, sin que nada lo tape ni lo esconda.
  Se comprueba dos veces, en ordenador y en móvil.

  Escenario: Todo el texto se puede leer
    Dado que abro la página
    Entonces en cada pestaña se puede leer todo el texto

  Escenario: Cada parada cuenta lo necesario
    Dado que abro la página
    Entonces cada parada muestra su hora, su nombre, qué es, por qué parar y sus notas
    Y cada parada que se busca en Google Maps muestra su enlace

  Escenario: Cada día empieza con lo esencial
    Dado que abro la página
    Entonces cada día muestra su ruta, la noche, el coche, la luz y una introducción
    Y cada día muestra de dónde a dónde va cada tramo de Google Maps
    Y los días con una alternativa la muestran al final

  Escenario: El resumen permite situarse
    Dado que abro la página
    Entonces el resumen muestra de cada día lo más destacado, la noche y el coche
    Y el resumen dice a qué hora se recoge y se devuelve el coche

  Escenario: Los preparativos están completos
    Dado que abro la página
    Entonces los preparativos muestran cada tarea con su explicación
    Y muestran todos los consejos
    Y muestran todas las fuentes con su enlace

  Escenario: Se sabe si el plan está al día
    Dado que abro la página
    Entonces en cada pestaña se ve la fecha de actualización

  Escenario: Las paradas que se pueden saltar se distinguen
    Dado que abro la página
    Entonces en la lista solo las paradas opcionales tienen el borde discontinuo
    Y en el mapa también
    Y la leyenda explica ese borde
