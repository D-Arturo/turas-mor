# language: es
Característica: Mapa del viaje

  Escenario: Todo está en Escocia
    Dados todos los días
    Entonces todas las paradas y noches caen dentro de Escocia
    Y las líneas del recorrido también

  Escenario: El mapa y la lista numeran igual las paradas
    Dados todos los días
    Entonces cada número del mapa está en la lista, y al revés

  Escenario: Las paradas de cada día se numeran en orden
    Dados todos los días
    Entonces las paradas con sitio en el mapa llevan los números 1, 2, 3… en la lista y en el mapa

  Escenario: Cada día se distingue por su color
    Dados todos los días
    Entonces cada día tiene un color para el tema claro y otro para el oscuro

  Escenario: El trazo discontinuo solo significa «si da tiempo»
    Dada la página
    Entonces las líneas del recorrido son continuas

  Escenario: El mapa solo cambia cuando lo decidimos
    Dada la página
    Entonces el programa del mapa tiene una versión exacta

  Escenario: El mapa no depende de una clave de Google
    Dada la página
    Entonces el mapa es de OpenFreeMap
    Y no usa el servicio de mapas de Google
