# language: es
Característica: Horarios
  El grupo sigue las horas de la página, así que tienen que cuadrar.

  Escenario: Las paradas van una detrás de otra
    Dados todos los días
    Entonces ninguna parada termina antes de empezar
    Y ninguna parada empieza antes de que acabe la anterior
