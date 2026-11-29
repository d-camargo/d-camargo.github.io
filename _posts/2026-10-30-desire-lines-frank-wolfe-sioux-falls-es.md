---
layout: post
title: "Sioux Falls y Frank-Wolfe: asignación de equilibrio en Desire Lines"
lang: es
ref: desire-lines-frank-wolfe-sioux-falls
category: "Ingeniería de Transporte"
image: /assets/images/posts/desire-lines-frank-wolfe-sioux-falls.webp
permalink: /es/2026/10/30/desire-lines-frank-wolfe-sioux-falls.html
---

La asignación de equilibrio es el problema que resuelven las herramientas de planificación del transporte cuando tienen en cuenta la congestión. El artículo de LeBlanc, Morlok y Pierskalla, de 1975, mostró cómo calcularla en una red vial, y la red que usa, Sioux Falls, se convirtió en el caso de prueba con el que se miden las implementaciones. La versión 0.7.1 de **Desire Lines** pasó a asignar por equilibrio con el algoritmo de Frank-Wolfe, y validé el resultado en esa misma red.

![Red de Sioux Falls dibujada con líneas de flujo de grosor variable sobre fondo oscuro](/assets/images/posts/desire-lines-frank-wolfe-sioux-falls.webp)

## Por qué importa el artículo de 1975

La historia hasta llegar a él tiene cuatro pasos:

- **1952:** Wardrop enuncia el principio del equilibrio del usuario: ningún conductor reduce su tiempo de viaje cambiando de ruta por su cuenta.
- **1956:** Beckmann, McGuire y Winsten muestran que ese equilibrio es la solución de un problema de optimización convexa. Ortúzar y Willumsen (2011) resumen la continuación: el principio data de 1952, la formulación matemática llegó cuatro años después, y "it took several more years" hasta que aparecieron algoritmos adecuados para la práctica.
- **1956:** Frank y Wolfe publican un algoritmo de programación no lineal.
- **1975:** LeBlanc, Morlok y Pierskalla (*Transportation Research* 9, 309-318) aplican Frank-Wolfe a la formulación de Beckmann y muestran que el equilibrio en una red vial es calculable. El caso de prueba es Sioux Falls.

Después de eso, la red se quedó. Está en la colección pública **Transportation Network Test Problems** (TNTP, de Hillel Bar-Gera), mantenida en el repositorio [bstabler/TransportationNetworks](https://github.com/bstabler/TransportationNetworks/tree/master/SiouxFalls). El README de la colección dice que la red "was used in many publications" y que sirve para depurar código ("good for code debugging"). Ese es el uso que le doy aquí.

## El problema y la red

Con congestión, el tiempo de viaje depende del flujo en el enlace, y el flujo depende del tiempo, porque los conductores eligen la ruta según el tiempo. El **todo o nada** (AoN) ignora ese bucle: carga toda la demanda en el camino más corto en flujo libre. Sirve de diagnóstico de dónde faltaría capacidad, pero no es un equilibrio.

**Frank-Wolfe** (FW) resuelve el bucle de forma iterativa. En cada iteración, carga todo o nada con los tiempos actuales, lo que da una dirección, y decide cuánto avanzar en ella mediante una **búsqueda lineal** sobre la función de Beckmann. Ortúzar y Willumsen describen el mismo mecanismo: el último todo o nada entrega una dirección de descenso. El **MSA** (promedios sucesivos) usa la misma dirección, pero avanza un paso fijo de 1/k en la iteración k, sin búsqueda.

El tiempo en cada enlace sigue la función **BPR**, con los parámetros habituales de la colección:

`t = t0 · (1 + 0,15 · (v/c)^4)`

donde `t0` es el tiempo en flujo libre, `v` el volumen y `c` la capacidad.

Los datos de la red, según el README del TNTP:

- 24 zonas y nodos, 76 enlaces dirigidos, 528 pares O/D con demanda y 360.600 viajes.
- La propia colección advierte que la red "is not considered as a realistic one".
- Las coordenadas de los nodos se generaron artificialmente para reproducir el diagrama del artículo.
- La demanda del artículo (Tabla 1) está en miles de vehículos por día. En el TNTP se multiplicó por 100, lo que equivale a 0,1 del flujo diario, y puede leerse como flujo horario aproximado.
- Los tiempos de flujo libre están en 0,01 h.
- Existen otras versiones, ligeramente distintas, de la red en otras publicaciones. Por eso la comparación de abajo es con la versión TNTP, y no "con el artículo".

![Red de Sioux Falls con 24 nodos numerados y 76 enlaces dirigidos dibujados en pares; el grosor de cada enlace es proporcional a su capacidad](/assets/images/posts/desirelines01/1.webp)

*Figura 1. La red. Cada par de líneas es un par de enlaces de sentidos opuestos. El grosor es la capacidad, y la leyenda muestra cuatro valores de referencia (5.000, 10.000, 20.000 y 25.000).*

La figura 2 muestra la misma red con la demanda encima. Esas son las **líneas de deseo**, el mismo concepto que apareció en el [post sobre la matriz Origen y Destino](/es/2026/10/27/matriz-origen-destino-como-leer-la-tabla-y-cuando-apilar.html): la línea de deseo muestra hacia dónde quieren ir las personas, y la asignación muestra por dónde van.

![Líneas de deseo de Sioux Falls: rectas entre los 24 nodos, con grosor y opacidad crecientes según el número de viajes entre cada par; las más gruesas se concentran en torno al nodo 10](/assets/images/posts/desirelines01/2.webp)

*Figura 2. Líneas de deseo. Cada recta une un par de zonas, sumando los viajes de ida y de vuelta. El grosor es el número de viajes del par (leyenda: 200, 800, 1.600 y 2.400).*

## Desire Lines en este tema

El panel **Asignación en carreteras** del complemento ofrece tres métodos: AoN, MSA y Frank-Wolfe. FW es el valor predeterminado del panel, con 100 iteraciones y gap relativo de 0,001. Antes de la versión 0.7, el valor predeterminado eran 10 iteraciones de MSA.

La figura 3 es el resultado de FW con 100 iteraciones en la red de Sioux Falls.

![Red de Sioux Falls con el flujo asignado por Frank-Wolfe en 100 iteraciones; el grosor del enlace es el volumen y el color va del gris claro al marrón oscuro según la razón volumen/capacidad](/assets/images/posts/desirelines01/3.webp)

*Figura 3. Flujo asignado por FW en 100 iteraciones. El grosor es el volumen (leyenda: 2.000, 5.000, 10.000 y 20.000, en la unidad de la demanda del TNTP, leída como flujo horario aproximado) y el color es la razón v/c, de 0 a 2,56 en la barra de colores. La mayor razón aparece en los enlaces entre los nodos 6 y 8.*

### Validación contra la solución de referencia

Para cada enlace, el error es `|v − vref| / vref`, con `vref` tomado de la solución de referencia del TNTP (`SiouxFalls_flow.tntp`). El tiempo total de viaje en el sistema (TSTT) de referencia es 7.480.225.

| Escenario | Error máximo | Error medio | TSTT | Gap relativo |
|---|---|---|---|---|
| MSA, 10 iteraciones (valor predeterminado anterior) | 69,6 % | 13,7 % | 9.342.350 | 0,102 |
| MSA, 100 iteraciones | 8,9 % | 1,5 % | 7.622.065 | 0,0092 |
| Frank-Wolfe, 50 iteraciones | 5,3 % | 0,96 % | 7.484.340 | 0,0031 |
| **Frank-Wolfe, 100 iteraciones (valor predeterminado)** | **2,3 %** | **0,46 %** | **7.476.227** | **0,0014** |
| Frank-Wolfe, 300 iteraciones | 0,71 % | 0,14 % | 7.478.543 | 0,0004 |

La figura 4 pone lado a lado el error por enlace del valor predeterminado anterior y del actual.

![Dos mapas de Sioux Falls lado a lado con el error por enlace: a la izquierda MSA con 10 iteraciones, con muchos enlaces en marrón oscuro; a la derecha Frank-Wolfe con 100 iteraciones, casi todos en gris claro](/assets/images/posts/desirelines01/4.webp)

*Figura 4. Error por enlace contra la solución de referencia. La escala va de 0 a 10 %, y los valores superiores aparecen en el color del extremo de la barra. A la izquierda, MSA con 10 iteraciones (error máximo 69,6 %, medio 13,7 %). A la derecha, Frank-Wolfe con 100 iteraciones (error máximo 2,3 %, medio 0,46 %).*

Un detalle sobre el gap. Con 100 iteraciones, FW termina con un gap de 0,0014, por encima de la tolerancia de 0,001. Quien cierra la ejecución con el valor predeterminado del panel es el límite de iteraciones, y no la tolerancia. En esta red, el gap de FW baja de 0,001 por primera vez en la iteración 132. No decrece de forma monótona: oscila de una iteración a otra, como se ve en la figura 5.

![Gráfico del gap relativo en escala logarítmica contra la iteración k, de 1 a 300, para MSA en gris y Frank-Wolfe en dorado, con una línea discontinua en 10 elevado a menos 3](/assets/images/posts/desirelines01/5.webp)

*Figura 5. Convergencia. Eje x: iteración k. Eje y: gap relativo en escala logarítmica. La línea discontinua marca 10⁻³, la tolerancia predeterminada del panel.*

### Cuántas iteraciones menos

En lugar de repetir un factor de la documentación, medí en las series de gap de las dos ejecuciones de 300 iteraciones:

- FW llega a un gap de 0,0031 en la iteración 50. MSA solo llega a ese nivel en la iteración 297, unas 6 veces más.
- FW con 100 iteraciones tiene un gap de 0,0014. MSA, al cabo de 300 iteraciones, está en 0,0031, más del doble, y nunca alcanza 0,0014 dentro de las 300.

Lo que esto dice vale para esta red y para este criterio (el gap). En otras redes la razón puede cambiar.

## Límites de Frank-Wolfe

Ortúzar y Willumsen describen el comportamiento que muestra la figura 5: Frank-Wolfe "tends to converge rapidly over early iterations but less so as it starts to approach the optimum", y los flujos en los enlaces tienden a oscilar entre iteraciones, lo que dificulta la precisión final. Los mismos autores presentan alternativas que trabajan en el espacio de los flujos por camino, como el algoritmo de proyección de gradiente de Jayakrishnan et al. (1994), y afirman que tienen mejores propiedades de convergencia en redes grandes y congestionadas. Desire Lines hoy ofrece AoN, MSA y FW. No hay un método basado en caminos en el complemento, y este post no promete uno.

## Una lección de preparación de datos

El error no siempre viene del algoritmo. La sección 6 de la documentación de métodos registra un caso: con los mismos datos del TNTP y la misma configuración, tratar **cada entidad como doble sentido** en lugar de sentido único lleva el error máximo a 73,6 %, el error medio a 19,4 % y el TSTT a 3.743.234, cerca de la mitad del valor de referencia.

El motivo es la capacidad. La red del TNTP ya trae los dos sentidos como enlaces separados, 38 pares de enlaces opuestos. Si el complemento genera los dos sentidos para cada entidad, cada sentido pasa a tener dos arcos paralelos, con la misma capacidad, y la capacidad efectiva se duplica. Con el doble de capacidad, el tiempo de viaje baja y el TSTT baja con él.

En QGIS, revisa el **campo de sentido** de la capa de carreteras antes de asignar. El complemento lee `mao_unica` (también reconoce `oneway`, `one_way` y `sentido_unico`). Si es verdadero, genera solo el arco en el sentido de la geometría. Si es falso, genera los dos sentidos. Una malla que ya viene con un registro por sentido debe estar marcada como de sentido único.

## Reproducir y comprobar

Los datos y la prueba están en el repositorio del complemento, en [github.com/d-camargo/desire_lines](https://github.com/d-camargo/desire_lines): la red en `test/data/sioux_falls` y la prueba en `test/test_sioux_falls_ue.py`. La prueba ejecuta FW con 300 iteraciones y MSA con 500, y compara con la solución de referencia, con tolerancias de 2 % en el error máximo, 0,5 % en el error medio y 0,5 % en el TSTT para FW. Si un cambio en el código empeora el resultado, la prueba falla. Es el benchmark como contrato.

## Próximo paso

Sioux Falls es un laboratorio. El próximo paso es ejecutar el mismo motor sobre la malla real que entrega GisBR, descrita en el [post sobre redes de transporte y asignación](/es/2026/10/17/gisbr-redes-de-transporte-enrutamiento-asignacion.html). Ese es el tema del próximo post.

La versión 0.7.1 está disponible en el repositorio del complemento en GitHub, y la [documentación](https://desirelines.dcamargo.com.br) describe el panel.

## Referencias

- Wardrop, J. G. (1952). Some theoretical aspects of road traffic research. *Proceedings of the Institution of Civil Engineers*, Part II, 1, 325-378.
- Beckmann, M., McGuire, C. B., Winsten, C. B. (1956). *Studies in the Economics of Transportation*. Yale University Press.
- Frank, M., Wolfe, P. (1956). An algorithm for quadratic programming. *Naval Research Logistics Quarterly*, 3, 95-110.
- LeBlanc, L. J., Morlok, E. K., Pierskalla, W. P. (1975). An efficient approach to solving the road network equilibrium traffic assignment problem. *Transportation Research*, 9, 309-318.
- Ortúzar, J. de D., Willumsen, L. G. (2011). *Modelling Transport*. Wiley.
- Bar-Gera, H. *Transportation Network Test Problems* (TNTP). Repositorio [bstabler/TransportationNetworks](https://github.com/bstabler/TransportationNetworks), carpeta SiouxFalls.
