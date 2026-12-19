# language: es
Característica: Enlaces a Google Maps
  Durante el viaje se navega con Google Maps, abierto desde la página.

  Escenario: Cada parada abre su sitio
    Dados todos los días
    Entonces el enlace de cada parada busca ese lugar en Google Maps

  Escenario: Los tramos de un día recorren todas sus paradas
    Dados todos los días
    Entonces los tramos pasan por todas las paradas, en orden y sin cortes

  Escenario: En los días de coche se navega en coche
    Dados los días 15, 16 y 17
    Entonces los tramos son en coche

  Escenario: En Edimburgo se navega a pie
    Dado el día 18
    Entonces los tramos son a pie

  Escenario: Los tramos se pueden abrir en el móvil
    Dados todos los días
    Entonces ningún tramo tiene más de 3 paradas intermedias
    Y ningún enlace de tramo pasa de 2048 caracteres
