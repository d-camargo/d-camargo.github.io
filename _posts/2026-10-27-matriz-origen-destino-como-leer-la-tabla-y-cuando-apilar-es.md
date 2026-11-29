---
layout: post
title: "Matriz Origen y Destino: cómo leer la tabla y cuándo apilar los datos"
description: "Matriz origen destino (O/D): cómo leer filas, columnas, diagonal y totales marginales y cuándo guardar los datos apilados para Python, R y QGIS."
lang: es
ref: matriz-origem-e-destino-como-ler-a-tabela-e-quando-empilhar
category: "Ingeniería de Transporte"
image: /assets/images/posts/matriz-origem-e-destino-como-ler-a-tabela-e-quando-empilhar.webp
permalink: /es/2026/10/27/matriz-origen-destino-como-leer-la-tabla-y-cuando-apilar.html
---

Todo estudio de demanda de transporte empieza con una pregunta simple: cuántas personas salen de cada lugar y hacia dónde van. La **matriz Origen y Destino (O/D)** es la tabla que guarda esa respuesta. En este post explico cómo se construye y cómo leer sus filas, columnas y diagonal. También muestro por qué hoy los mismos datos suelen guardarse en otro formato, el apilado.

![Mapa de líneas de deseo: viajes de todos los municipios convergiendo hacia un polo, con grosor proporcional al flujo](/assets/images/posts/matriz-origem-e-destino-como-ler-a-tabela-e-quando-empilhar.webp)

## Antes de la matriz: zonas y centroides

Para contar viajes, primero se divide el territorio en **Zonas de Análisis de Tráfico** (TAZ, del inglés *Traffic Analysis Zones*). Cada zona es un área tratada como unidad. En el modelo, se representa con un único punto, el **centroide**, desde donde los viajes "salen" y adonde "llegan".

En Brasil, la referencia práctica es la [Encuesta Origen y Destino del Metro de São Paulo](https://www.metro.sp.gov.br/pesquisa-od/). En cualquier encuesta, la elección de las zonas no es neutra: lo que queda dentro de una zona desaparece del análisis entre zonas.

## Qué es la matriz O/D

Formalmente, la matriz O/D es una tabla cuadrada de doble entrada, con tantas filas y columnas como zonas existen (n x n). Cada celda `T_ij` guarda el volumen de viajes que parten de la zona de origen `i` y terminan en la zona de destino `j`. Ese volumen corresponde a un período definido ([IPEA](https://repositorio.ipea.gov.br/server/api/core/bitstreams/73062b38-3c78-4aae-9c44-590ab3a3cebd/content)). El período importa: una matriz de la hora pico de la mañana y otra del día completo describen fenómenos distintos.

La modelación clásica de la demanda tiene cuatro etapas: generación de viajes, distribución, partición modal y asignación a la red. La matriz O/D es el producto de la segunda etapa, cuando los viajes generados en cada zona se distribuyen entre los destinos posibles ([MIT, clase sobre el modelo de cuatro etapas](https://ocw.mit.edu/courses/1-201j-transportation-systems-analysis-demand-and-economics-fall-2008/a73e9a7cb5edbbd0d0b955ca172c0856_MIT1_201JF08_lec05.pdf)).

## Cómo leer: filas, columnas y diagonal

La convención de lectura es estable: **las filas son orígenes y las columnas son destinos**. Con tres zonas, A, B y C, la tabla queda así:

| Origen \ Destino | A | B | C | Total producido |
|---|---|---|---|---|
| **A** | `T_AA` | `T_AB` | `T_AC` | `O_A` |
| **B** | `T_BA` | `T_BB` | `T_BC` | `O_B` |
| **C** | `T_CA` | `T_CB` | `T_CC` | `O_C` |
| **Total atraído** | `D_A` | `D_B` | `D_C` | `T` |

La **diagonal principal** (`T_AA`, `T_BB`, `T_CC`, donde origen y destino coinciden) registra solamente los **viajes intrazonales**: desplazamientos que empiezan y terminan dentro de la misma zona. Las demás celdas guardan los **viajes interzonales**. El [informe del IPEA](https://repositorio.ipea.gov.br/server/api/core/bitstreams/73062b38-3c78-4aae-9c44-590ab3a3cebd/content) llama la atención sobre el peso de estos viajes retenidos en la diagonal. Ese peso depende del diseño de la zonificación.

## Los totales marginales muestran los polos

Sumar una fila da el total de viajes **producidos** por la zona de origen: `O_i = Σ_j T_ij`. Sumar una columna da el total de viajes **atraídos** por la zona de destino: `D_j = Σ_i T_ij`. La suma de todas las celdas es el total de viajes del área de estudio, y es la misma por filas o por columnas ([MIT](https://ocw.mit.edu/courses/1-201j-transportation-systems-analysis-demand-and-economics-fall-2008/a73e9a7cb5edbbd0d0b955ca172c0856_MIT1_201JF08_lec05.pdf); [TU Delft](https://ocw.tudelft.nl/wp-content/uploads/transportation-lecturenotes.pdf)).

En la práctica, estos totales responden una pregunta frecuente de planificación: qué zonas generan muchos viajes y cuáles atraen muchos. En general, las que generan son barrios residenciales, y las que atraen son centros de empleo y servicios.

## Producción-Atracción no es Origen-Destino

Hay una distinción que confunde a mucha gente. La **matriz de Producción-Atracción (PA)** organiza los viajes a partir del domicilio de quien viaja, sin importar el sentido del recorrido. Así, el viaje al trabajo y el regreso a casa cuentan para la misma zona productora. La **matriz O/D**, en cambio, es direccional y está ligada a un recorte de tiempo.

Por eso la matriz O/D de la hora pico de la mañana es asimétrica, con un flujo fuerte de la periferia hacia el centro. La de la hora pico de la tarde muestra el movimiento inverso. Quien usa una matriz PA como si fuera O/D pierde esa dirección.

## Ajustar la matriz a los totales observados

Una matriz que viene de una muestra o de un modelo rara vez coincide con los conteos reales de tráfico o de pasajeros. Para compatibilizar ambas cosas se usa el **balanceo biproporcional**, conocido como *Iterative Proportional Fitting* (IPF) o método de Furness y Fratar. Reescala filas y columnas de forma alternada hasta que los totales marginales de la matriz converjan a los volúmenes observados ([MIT, clase sobre inferencia O/D](https://ocw.mit.edu/courses/1-258j-public-transportation-systems-spring-2017/885a09028bf362983423907d32d179d5_MIT1_258JS17_lec10.pdf); [IPEA](https://repositorio.ipea.gov.br/server/api/core/bitstreams/73062b38-3c78-4aae-9c44-590ab3a3cebd/content)).

Otra familia de métodos es el **modelo gravitacional doblemente restringido**. Distribuye los viajes según la **impedancia**, es decir, el costo de ir de una zona a otra (tiempo, distancia o costo generalizado). Al mismo tiempo, respeta los totales de producción y de atracción ([TU Delft](https://ocw.tudelft.nl/wp-content/uploads/transportation-lecturenotes.pdf)). Las mismas notas de TU Delft también tratan métodos que actualizan la matriz mediante factores de crecimiento.

## De dónde vienen los datos

Las encuestas domiciliarias decenales, como la del [Metro de São Paulo](https://www.metro.sp.gov.br/pesquisa-od/), siguen siendo la verdad de campo usada para expandir la muestra estadísticamente. Se vienen combinando con microdatos de **recaudo electrónico** (tarjetas inteligentes, los *smart cards*), que registran cada abordaje. Una [tesis de maestría de la Escuela Politécnica de la USP](https://teses.usp.br/teses/disponiveis/3/3138/tde-10072024-082128/pt-br.html) muestra cómo construir matrices O/D del transporte público a partir de esos registros, encadenando los viajes de cada tarjeta.

Las fuentes nuevas traen sus propios cuidados. Un [estudio con datos de red celular en Norrköping, Suecia](https://doi.org/10.1155/2020/3267474), comparó la demanda inferida a partir de los teléfonos con el modelo de demanda del municipio. La concordancia fue débil con la zonificación original. Pasó a ser significativa cuando los viajes se agregaron en menos zonas. Los autores también observaron diferencias sistemáticas entre las matrices según el método usado para extraer los viajes.

## El formato apilado (stacked)

La tabla n x n es la forma clásica de mostrar la matriz, pero no es la forma más práctica de guardarla. En el **formato apilado** (también llamado largo, o *tidy*), cada fila de la tabla es un par origen-destino. El flujo y los demás atributos quedan en columnas explícitas:

| origen | destino | viajes | modo | período |
|---|---|---|---|---|
| A | B | `T_AB` | autobús | pico mañana |
| A | C | `T_AC` | autobús | pico mañana |
| B | A | `T_BA` | automóvil | pico mañana |

El [informe de la Federal Highway Administration (FHWA)](https://www.fhwa.dot.gov/policyinformation/analysisframework/docs/long-distance_model_implementation_report_final.pdf) documenta este paso entre los datos tabulares de encuesta y los archivos de matriz usados por programas como TransCAD. El formato apilado encaja directamente en bases de datos relacionales y en bibliotecas de ciencia de datos como Pandas, GeoPandas y dplyr. También permite descartar los pares sin viajes, en lugar de guardar una celda con cero.

Además, el formato apilado es la entrada natural para generar **líneas de deseo** en QGIS. Cada fila de la tabla se convierte en un segmento que une dos centroides, con grosor proporcional al flujo.

La propia forma de la matriz está en discusión en la investigación. Un [artículo en IEEE Transactions on Intelligent Transportation Systems](https://doi.org/10.1109/tits.2019.2924971) sostiene que la matriz O/D tradicional puede perder información geográfica. Como alternativa, los autores proponen otra estructura, el tensor O/D, para alimentar modelos de pronóstico.

Un límite de este post: el material que reuní no incluye mediciones del costo de memoria ni de procesamiento de cada formato. Por eso no comparo desempeño aquí, solo la organización de los datos.

## Para llevar

Al abrir una matriz O/D, revisa cuatro cosas:

- la zonificación usada;
- el período que cubre;
- si la tabla es PA u O/D;
- si los totales marginales fueron ajustados a conteos observados.

Si el siguiente paso es un análisis en Python, en R o en un sistema de información geográfica, guarda los datos en formato apilado. Deja la tabla n x n para la hora de presentar.

## De la matriz a las líneas de deseo: el complemento Desire Lines

Para ese último paso desarrollé **Desire Lines**, un complemento que construye líneas de deseo a partir de una matriz O/D. Trabaja con las dos versiones discutidas en este post: la tabla n x n y el formato apilado. Así, la matriz puede entrar en el formato en que te llegó, y cada par origen-destino se convierte en una línea que une dos centroides.
