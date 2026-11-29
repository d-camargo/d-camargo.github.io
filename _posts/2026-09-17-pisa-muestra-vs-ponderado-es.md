---
layout: post
title: "Lo que el peso muestral de PISA hace con la proporción de escuelas públicas de Brasil"
lang: es
ref: pisa-amostra-vs-ponderado
permalink: /es/2026/09/17/pisa-muestra-vs-ponderado.html
category: "General"
image: /assets/images/posts/pisa-amostra-vs-ponderado.webp
---

El archivo de escuelas de PISA 2025 trae 1.053 filas para Brasil. Expandidas por el peso muestral, esas 1.053 escuelas representan una estimación de 51.846,5 escuelas. Contando fila por fila, la red pública es el 83,57 % de la muestra brasileña; expandiendo por el peso, es el 76,67 %. El dato es el mismo, la columna es la misma, y el desplazamiento de -6,90 puntos porcentuales entre los dos números no viene de ninguna corrección: viene de cuál de los dos objetos se está midiendo.

## El PUF es muestra, no registro

El Public Use File de PISA es el archivo que la OCDE publica con las escuelas y los estudiantes efectivamente encuestados en cada ciclo. No es el registro de escuelas de ningún país. Las 1.053 filas de Brasil en el archivo de la escuela son escuelas muestreadas, y las 30.140 filas de Brasil en el archivo del estudiante son estudiantes muestreados en la edad objetivo de PISA.

Contar filas, por lo tanto, no es contar escuelas. Sumar las filas de una categoría y dividir por el total de filas responde a una pregunta sobre la muestra ("¿qué fracción de las escuelas encuestadas es pública?"), en lugar de una sobre el país ("¿qué fracción de las escuelas brasileñas con alumnos de 15 años es pública?"). Las dos preguntas tienen respuestas diferentes, y la segunda exige el peso.

## Lo que hace el peso

Cada fila del PUF lleva el peso final del diseño muestral: `W_NRASCHBWT` en el archivo de la escuela (etiqueta `FINAL TRIMMED NONRESPONSE ADJUSTED SCHOOL WEIGHT`) y `W_FSTUWT` en el archivo del estudiante (`FINAL TRIMMED NONRESPONSE ADJUSTED STUDENT WEIGHT`). El peso indica cuántas unidades de la población representa cada fila.

Lo que importa es que ese peso varía de fila en fila. En Brasil, el promedio es de 49,2369 escuelas estimadas por escuela muestreada, pero es un promedio, no una constante: la muestra no es autoponderada. Como las escuelas de distintos estratos entran con pesos distintos, la composición de la muestra y la composición de la estimación poblacional no coinciden. Por eso la proporción de la red pública cae y la de la red privada sube cuando se cambia el conteo por la expansión: la muestra sobrerrepresenta a la red pública en relación con el peso que ella tiene en la población estimada de escuelas.

## Escuelas: las cuatro categorías

La pregunta que clasifica la red es `SC013Q01TA`, respondida por el director de la escuela. Tiene cuatro respuestas con filas en Brasil, y las cuatro entran en la tabla de abajo, incluidas las dos de no respuesta, porque quitarlas cambiaría el denominador sin avisar.

| Red (`SC013Q01TA`) | Muestra | % muestra | Ponderado (`W_NRASCHBWT`) | % ponderado | Δ pp |
|---|---|---|---|---|---|
| Pública | 880 | 83,5708% | 39.748,7131 | 76,6661% | -6,9047 |
| Privada | 116 | 11,0161% | 9.960,6427 | 19,2118% | +8,1957 |
| No administrada | 43 | 4,0836% | 1.761,8142 | 3,3981% | -0,6855 |
| Sin respuesta | 14 | 1,3295% | 375,3325 | 0,7239% | -0,6056 |
| **Total** | **1.053** | 100% | **51.846,5025** | 100% | |

![Gráfico de barras agrupadas: el peso muestral reduce la proporción pública a 76,7% y eleva la privada a 19,2%. Muestra (filas del PUF): Pública 83,6%, Privada 11,0%, No administrada 4,1%, Sin respuesta 1,3%. Ponderado (peso W_NRASCHBWT): Pública 76,7%, Privada 19,2%, No administrada 3,4%, Sin respuesta 0,7%.](/assets/images/posts/rede_brasil_amostra_vs_ponderado_2025.png)

La red privada es el caso más visible: 11,02 % de las filas, 19,21 % de la estimación expandida, un desplazamiento de 8,20 puntos porcentuales. Quien cite el primer número como "la proporción de escuelas privadas de Brasil en PISA" estará describiendo la muestra de la OCDE, y no el país.

## Estudiantes: el mismo mecanismo moviendo poco

El mismo cálculo en el archivo del estudiante, con el peso `W_FSTUWT`, produce un desplazamiento mucho menor: las 30.140 filas de Brasil representan 2.184.649,9 estudiantes estimados. La no respuesta de sexo en Brasil es cero, así que las filas se dividen solo en dos categorías.

| Sexo (`ST004D01T`) | Muestra | % muestra | Ponderado (`W_FSTUWT`) | % ponderado | Δ pp |
|---|---|---|---|---|---|
| Female | 15.413 | 51,138% | 1.093.288,3685 | 50,0441% | -1,0939 |
| Male | 14.727 | 48,862% | 1.091.361,5331 | 49,9559% | +1,0939 |
| **Total** | **30.140** | 100% | **2.184.649,9016** | 100% | |

El factor medio de expansión aquí es de 72,4834 estudiantes estimados por estudiante muestreado, y la composición por sexo se mueve 1,09 puntos porcentuales, frente a los 8,20 de la red privada. La lectura es directa: el peso desplaza la composición en la medida en que la característica observada se correlaciona con el peso. En la dimensión sexo, la muestra brasileña está cerca de ser autoponderada, así que ponderar cambia poco. En la dimensión red no lo está, y ponderar cambia bastante. El mecanismo es el mismo en los dos casos; lo que cambia es cuánto tiene para mover.

## Sobre qué denominador

Todos los porcentajes anteriores se calculan sobre el total de escuelas muestreadas de Brasil, las 1.053, con las 57 que no informaron la red incluidas en el denominador. Esa elección está declarada porque altera el resultado: sobre solo las 996 escuelas que informaron la red, la proporción pública de Brasil en la muestra es 88,3534 %, y no 83,5708 %.

Esto ya es un hallazgo registrado en esta base. La pregunta de red no se administra en todos los sistemas: 8 países y economías tienen el 100 % de las escuelas muestreadas sin respuesta a ella, y en Canadá el cambio de denominador mueve la proporción pública en 24,65 puntos porcentuales. Un porcentaje de red pública de este archivo que no diga sobre qué denominador se calculó es un número sin lectura posible.

## Las salvedades, sin suavizar

Esta revisión describe lo que el peso muestral hace con la composición del archivo, y nada más. Seis límites, en orden:

**El PUF es muestra, no registro.** Los conteos de filas son de escuelas y estudiantes encuestados por la OCDE. Ningún número de filas de este post debe leerse como total de establecimientos o de matrículas del país.

**La red viene de la declaración del director.** La clasificación pública/privada sale de la respuesta a `SC013Q01TA` en el cuestionario de la escuela, y no de un registro administrativo. No es directamente comparable con la clasificación de red del Censo Escolar del INEP, que tiene otro origen y otra regla.

**Un solo ciclo.** Estas bases cubren estrictamente PISA 2025. Toda comparación aquí es muestral contra ponderado dentro del mismo ciclo, nunca entre ciclos. Comparar con el ciclo anterior de PISA, o con cualquier ciclo más antiguo, exige descargar los archivos de ese ciclo y rehacer la armonización, lo que estos archivos no permiten por sí solos.

**El denominador está declarado, y importa.** Los porcentajes son sobre el total de escuelas muestreadas, incluidas las que no informaron la red. Sobre lo informado, los números son otros, y la sección anterior da los dos.

**La competencia está fuera del alcance.** Ninguna nota de PISA entra en esta revisión. No se usaron los plausible values, y la estimación oficial de competencia exige combinar los diez valores y propagar el error muestral por las réplicas, lo que es otro trabajo.

**La estimación es puntual, sin error estándar.** Los pesos de replicación que distribuye el PUF no se usaron aquí. Los totales y porcentajes ponderados son estimaciones puntuales, y este post no afirma nada sobre su intervalo de confianza.

## Lo que queda

Cuando el archivo es una muestra con pesos desiguales, contar filas y estimar población son dos cuentas diferentes sobre la misma columna, y las dos son correctas para preguntas diferentes. La aritmética cierra en los dos casos. Lo que mido determina la respuesta. La única regla es declarar lo que se midió.

---

*Fuente: OCDE, PISA 2025 Database. Cuestionario de la escuela (`CY09_MS_SCH_PUF.sav`) y cuestionario del estudiante (`CY09_MS_STU_PUF.sav`), ambos Public Use File del ciclo CY09. Los archivos brutos tienen `sha256` registrado, y la revisión, incluida la expansión por los pesos `W_NRASCHBWT` y `W_FSTUWT`, es reproducible a partir de ellos.*
