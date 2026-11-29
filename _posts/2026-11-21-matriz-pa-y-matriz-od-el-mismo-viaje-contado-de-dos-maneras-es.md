---
layout: post
title: "Matriz PA y matriz OD: el mismo viaje contado de dos maneras"
lang: es
ref: matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos
category: "Ingeniería de Transporte"
image: /assets/images/posts/matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos.webp
permalink: /es/2026/11/21/matriz-pa-y-matriz-od-el-mismo-viaje-contado-de-dos-maneras.html
---

Dos tablas pueden describir exactamente los mismos viajes de una ciudad y, aun así, tener casi todas las celdas distintas. Es el caso de la **matriz Producción-Atracción (PA)** y de la **matriz Origen-Destino (OD)**. Este post explica qué registra cada una, por qué el modelo de transporte usa las dos y cómo pasar de una a la otra. Los dos ejemplos numéricos provienen de material técnico del gobierno británico y de un curso de la Universidad de California en Irvine.

![Ilustración isométrica dividida por la mitad: a la izquierda, flechas conectan barrios residenciales con polos de empleo; a la derecha, vías, autobuses y tren con marcadores de origen y destino y relojes; en el centro, flechas en ciclo representan la conversión entre las dos matrices](/assets/images/posts/matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos.webp)

## Dónde aparecen estas matrices

La planificación clásica del transporte usa el **modelo de cuatro etapas**. La primera es la generación de viajes: cuántos viajes produce y atrae cada zona. Después vienen la distribución (hacia dónde van), la partición modal (por qué medio) y la asignación (por qué vías). El [Transportation Planning Handbook](https://doi.org/10.1002/9781119174660) (p. 239) señala este modelo como el enfoque más usado en la previsión de demanda.

La ciudad se divide en **Zonas de Análisis de Tráfico (ZAT)**, áreas pequeñas que funcionan como unidades de conteo. Una matriz de viajes es una tabla en la que cada fila y cada columna es una zona. Cada celda guarda cuántos viajes unen ese par.

La pregunta que separa PA de OD es simple: ¿qué representa la fila de la tabla? En la matriz PA, la fila es la zona donde el viaje se **produce**. En la matriz OD, la fila es la zona de la que el vehículo o la persona **sale físicamente**.

## Matriz PA: anclada en el hogar de quien viaja

En los viajes **basados en el hogar** (en inglés, *home-based*, como casa-trabajo o casa-escuela), la producción es siempre el extremo residencial. No importa el sentido del desplazamiento: en la ida al trabajo y en el regreso a casa, la zona de producción sigue siendo donde vive la persona. La **atracción** es el extremo de la actividad, como el empleo, la escuela o el comercio. La distinción entre los dos formatos se trata en el Apéndice D de la [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf), orientación técnica del Departamento de Transporte del Reino Unido. El material del curso de planificación de la [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) también la trata.

Como consecuencia, la matriz PA de un día completo es marcadamente **asimétrica**. La celda residencia a trabajo acumula la ida y el regreso de ese par de zonas. La celda inversa queda con poco o nada. Esa asimetría es información útil: muestra el desequilibrio entre barrios dormitorio y polos de empleo.

Hay una excepción. En los viajes **no basados en el hogar** (*non-home-based*, como trabajo a restaurante o tienda a banco), ningún extremo es la casa. En ese caso, la convención trata el origen como producción y el destino como atracción. Así, esos viajes ya nacen en formato OD ([TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)).

## Matriz OD: geografía, sentido y horario

La matriz OD registra el movimiento físico. El **origen** es el punto donde el desplazamiento comienza en un momento determinado, y el **destino** es donde termina. Por eso la matriz OD solo tiene sentido asociada a un período: hora punta de la mañana, hora punta de la tarde, valle o el día completo. El [Transportation Planning Handbook](https://doi.org/10.1002/9781119174660) (p. 1068) también trata la demanda como estimada por período del día.

En el día completo, la matriz OD tiende a la **simetría**: quien va de la zona i a la zona j por la mañana suele volver de j a i por la tarde. El ejemplo de dos zonas de la [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf), más abajo, muestra ese equilibrio. Dentro de una hora punta, sin embargo, está desbalanceada y es casi unidireccional. El ejercicio de cinco zonas de la [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf), también más abajo, ilustra el caso: en la hora punta de la mañana, los viajes solo salen de las zonas residenciales.

Un estudio de posgrado de la [Virginia Tech](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/946a10c8-15a1-470f-8305-16b282041618/content) añade otra diferencia. En la tabla PA, la suma de las producciones de la región es igual a la suma de las atracciones. Las matrices OD por período no tienen esa propiedad.

## Ejemplo con dos zonas

El ejemplo didáctico del Apéndice D de la [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf) usa una región con dos zonas. En la Zona 1 viven 10.000 personas que trabajan en la Zona 2. En la Zona 2 viven 1.000 personas que trabajan en la Zona 1. Todas hacen una ida y un regreso por día, lo que da 22.000 viajes.

En la matriz PA diaria, la fila de la Zona 1 recibe los 20.000 viajes de sus residentes (10.000 idas más 10.000 regresos), todos atraídos por la Zona 2. La fila de la Zona 2 recibe 2.000 viajes, atraídos por la Zona 1.

| PA (día) | Zona 1 | Zona 2 |
|---|---|---|
| **Zona 1** | 0 | 20.000 |
| **Zona 2** | 2.000 | 0 |

En la matriz OD diaria, lo que cuenta es el sentido físico. De 1 a 2 van las 10.000 idas de los residentes de la Zona 1 y los 1.000 regresos de los residentes de la Zona 2: 11.000 viajes. De 2 a 1 van las 1.000 idas de los residentes de la Zona 2 y los 10.000 regresos de los residentes de la Zona 1: también 11.000.

| OD (día) | Zona 1 | Zona 2 |
|---|---|---|
| **Zona 1** | 0 | 11.000 |
| **Zona 2** | 11.000 | 0 |

El total es el mismo en las dos tablas (22.000 viajes). Las celdas internas, sin embargo, cuentan historias distintas: la PA muestra quién vive dónde y trabaja dónde; la OD muestra cuánto tráfico pasa en cada sentido.

## Por qué el modelo usa las dos

Las etapas de generación y distribución trabajan en formato PA. La producción de cada zona depende de datos del hogar (población, ingreso), y la atracción depende del uso del suelo (empleos, matrículas, área comercial). Mantener ese vínculo permite que el modelo responda a cambios demográficos y de uso del suelo. La orientación británica de modelación de demanda variable recomienda operar en formato PA, o en estructura de *tours* (cadenas de viajes), por este motivo ([TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)).

La etapa de asignación de tráfico hace lo contrario. Carga vehículos en los tramos de la red vial para estimar demoras y congestión. Para eso, necesita saber en qué sentido y a qué hora ocurre cada viaje. En la descripción de [Hoel y coautores](https://openlibrary.org/isbn/9780495667896) (p. 637), la asignación parte de los pares origen-destino y de la tasa con que los vehículos salen de cada origen a lo largo del tiempo. Esos datos forman una matriz OD. Por lo tanto, la asignación exige matrices OD por período.

Los libros de referencia del modelo de cuatro etapas describen el mismo paso. Según [McNally](https://doi.org/10.1108/9780857245670-003) (p. 15), las matrices que salen de la distribución están en formato PA. Se convierten a OD porque la elección de ruta exige ese formato, con ajuste por período del día. [Ortúzar y Willumsen](https://doi.org/10.1002/9781119993308) registran el mismo punto: antes de la asignación, la matriz PA tiene que convertirse en una matriz OD direccional.

El informe de la Federal Highway Administration (FHWA) sobre [modelación multirresolución](https://www.fhwa.dot.gov/publications/research/operations/21082/21082.pdf) registra la misma exigencia para la **asignación dinámica de tráfico** (DTA, por sus siglas en inglés) y para la microsimulación. Las dos usan matrices OD variables en el tiempo. De ese informe, solo se pudo consultar el resumen.

## Cómo convertir PA en OD

La conversión se hace inmediatamente antes de la asignación, separando viajes de ida y de regreso por franja horaria ([TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)). El material de la [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) escribe la regla así:

**T<sub>ij</sub><sup>OD</sup> = PAFactor × T<sub>ij</sub><sup>PA</sup> + APFactor × T<sub>ji</sub><sup>PA</sup>**

El **PAFactor** es la fracción de los viajes de ese motivo que ocurre en el período en el sentido de ida (de la producción a la atracción). El **APFactor** es la fracción que ocurre en el sentido de regreso. El segundo término usa la matriz PA **transpuesta** (T<sub>ji</sub> en lugar de T<sub>ij</sub>). El motivo es físico: el regreso de quien vive en j y trabaja en i es un desplazamiento de i a j.

Esos factores salen de la distribución de los horarios de ida y de regreso. [Ortúzar y Willumsen](https://doi.org/10.1002/9781119993308) observan que esa información se obtiene mejor en una encuesta de hogares. También existen valores de referencia. Un [informe de parámetros de previsión de demanda](https://doi.org/10.17226/14665) (p. 165) trae una tabla de distribuciones por período del día, por motivo de viaje y por sentido.

En el día completo, con ida y regreso equilibrados, cada factor vale la mitad. Aplicando esto al ejemplo de las dos zonas: la mitad de 20.000 (10.000) más la mitad de 2.000 (1.000) da los 11.000 viajes de 1 a 2. El cálculo para el sentido inverso da el mismo valor, lo que reproduce la matriz OD simétrica.

## Ejemplo con cinco zonas y horarios distintos

El ejercicio de la [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) usa una región hipotética de cinco zonas. Las zonas 3 y 5 son solo residenciales y producen 300 y 700 viajes casa-trabajo. Las zonas 1, 2 y 4 son polos de empleo y atraen 450, 250 y 300 viajes. Como solo dos zonas producen y solo tres atraen, la matriz PA cabe en una tabla compacta de 2x3, con 1.000 viajes diarios.

En la hora punta de la mañana del ejercicio, el factor de regreso es nulo. Solo hay viajes que salen de 3 y 5 hacia 1, 2 y 4. Por eso, las filas de las zonas de empleo quedan en cero en la matriz OD.

En la hora punta de la tarde, el flujo se invierte casi por completo: las salidas parten de 1, 2 y 4 hacia 3 y 5. Queda una parte pequeña de idas. Para acomodar esos flujos en los dos sentidos, la matriz OD necesita la estructura completa de 5x5. La matriz PA de 2x3 se convierte en una OD de 5x5 distinta para cada período.

## De personas a vehículos

La distribución produce **viajes-persona**, y la asignación vial trabaja con **viajes-vehículo**. El paso siguiente divide cada celda de la matriz OD horaria por la **ocupación media vehicular** (AVO, por sus siglas en inglés), que cambia según el motivo. En el ejercicio de la [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf), la ocupación adoptada para casa-trabajo es de cerca de 1,10 personas por vehículo. Para otros motivos basados en el hogar, es de cerca de 1,40.

Las matrices de vehículos comerciales y de carga, que ya nacen en formato OD, se suman después de esto. El manual del Departamento de Transporte de Carolina del Norte ([NCDOT](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf)) describe esa separación por clase de vehículo: automóviles, camiones y tractocamiones. El mismo manual trata la conversión de volúmenes diarios en matrices horarias. En la literatura de logística urbana, [Taniguchi](https://openlibrary.org/isbn/9781482208924) (p. 102) también trabaja con matrices OD de carga separadas por tipo de vehículo.

## El riesgo de ajustar solo la matriz OD

Los conteos de tráfico en campo y los sensores automáticos miden únicamente flujo físico, es decir, información OD. Una técnica de ajuste es el balanceo iterativo NCHRP 255, descrito por el [NCDOT](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf). Otra es la **estimación de matriz OD por conteos** (ODME, por sus siglas en inglés). Las dos ajustan la matriz para reproducir los volúmenes observados.

El ajuste tiene un costo. La [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf) advierte que calibrar la matriz OD directamente con conteos puede deshacer la coherencia con el comportamiento que la matriz PA llevaba. Ese comportamiento es la relación entre dónde viven las personas y dónde están las actividades. Una matriz que coincide con los conteos de hoy no garantiza una buena previsión para un escenario con otro uso del suelo.

## Qué llevarse de aquí

La matriz PA responde quién produce y quién atrae viajes, y por eso alimenta la generación y la distribución. La matriz OD responde por dónde y cuándo pasa el tráfico, y por eso alimenta la asignación. La conversión entre ellas depende de factores de ida y regreso por período y de la transposición de la matriz. Una observación sobre las fuentes: los dos ejemplos numéricos provienen de un documento técnico de gobierno y de material de curso, no de un artículo revisado por pares. Los libros citados sirven de apoyo conceptual. Si trabajas con un modelo de demanda, conviene verificar en qué formato está cada matriz antes de compararla con conteos o cargarla en la red.

## Referencias

- Department for Transport (2020). *TAG Unit M2.1: Variable Demand Modelling*. UK Government. [Enlace](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf).
- Department for Transport (2020). *TAG Unit M2.2: Base Year Demand Matrix Development*. UK Government. [Enlace](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf).
- Federal Highway Administration (2021). *Multiresolution Modeling for Traffic Analysis: State-of-Practice and Gap Analysis Report* (FHWA-HRT-21-082). U.S. Department of Transportation. [Enlace](https://www.fhwa.dot.gov/publications/research/operations/21082/21082.pdf).
- Hoel, L. A., Garber, N. J., Sadek, A. W. (2011). *Transportation Infrastructure Engineering: A Multimodal Integration*. Cengage Learning. [ISBN 9780495667896](https://openlibrary.org/isbn/9780495667896).
- McNally, M. G. (2007). The Four-Step Model. En: *Handbook of Transport Modelling*. Emerald Group Publishing. [DOI](https://doi.org/10.1108/9780857245670-003).
- McNally, M. G. (2024). *CEE 123 Transport Systems 3: Planning & Forecasting, Homework #7: Trip Table Adjustments (Solutions)*. University of California, Irvine. [Enlace](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf).
- Meyer, M. D. (ed.) (2016). *Transportation Planning Handbook*. Wiley. [DOI](https://doi.org/10.1002/9781119174660).
- North Carolina Department of Transportation (2019). *Origin-Destination Matrix Volume Development Techniques for the North Carolina Department of Transportation*. NCDOT, Transportation Planning Branch. [Enlace](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf).
- Ortúzar, J. de D., Willumsen, L. G. (2011). *Modelling Transport*. Wiley. [DOI](https://doi.org/10.1002/9781119993308).
- Cambridge Systematics et al. (2012). *Travel Demand Forecasting: Parameters and Techniques* (NCHRP Report 716). Transportation Research Board. [DOI](https://doi.org/10.17226/14665).
- Taniguchi, E., Thompson, R. G. (eds.) (2015). *City Logistics: Mapping the Future*. CRC Press. [ISBN 9781482208924](https://openlibrary.org/isbn/9781482208924).
- Virginia Tech (2004). *Origin-Destination Trip Table Generation and Estimation Techniques*. VTechWorks. [Enlace](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/946a10c8-15a1-470f-8305-16b282041618/content).
