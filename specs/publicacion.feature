# language: es
Característica: Publicación
  Lo que se sube es lo que ve el grupo.

  Escenario: La página guardada está al día
    Dada la página
    Entonces la página guardada es igual a la que sale de los datos

  Escenario: El programa de la página está bien escrito
    Dada la página
    Entonces su código no tiene errores de escritura

  Escenario: Todas las paradas tienen sus datos completos
    Dados todos los días
    Entonces ninguna parada tiene datos de más ni de menos

  Escenario: Cada preparativo se marca por separado
    Dada la lista de preparativos
    Entonces no hay dos preparativos que compartan marca
