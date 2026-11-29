---
layout: post
title: "Logis: planificación de rutas de recolección de residuos en QGIS"
lang: es
ref: logis-plugin-qgis-coleta-residuos
permalink: /es/2026/08/26/logis-plugin-qgis-coleta-residuos.html
category: "Ingeniería de Transporte"
image: /assets/images/posts/logis-coleta-residuos.webp
---

Logis, mi nuevo complemento para QGIS, fue aprobado en el repositorio oficial de complementos en la versión **0.1.8**, marcada como experimental. Reúne herramientas de logística en tres módulos, y lo que motivó este post es el de recolección de residuos urbanos: sectorizar el municipio, trazar el recorrido del camión calle por calle y medir qué parte del trayecto es productiva.

![Recorrido de recolección de residuos sobre una red vial urbana en vista isométrica](/assets/images/posts/logis-coleta-residuos.webp)

## Casi nada gratuito para la logística urbana

Quien necesita planificar recolección, entrega o localización de instalaciones en Brasil tiene hoy dos caminos. El primero es el software propietario de ruteo, que resuelve el problema y cobra una licencia anual fuera del presupuesto de la mayoría de los municipios pequeños. El segundo es el código de investigación, publicado como script o notebook, que funciona pero presupone un entorno Python montado, dependencias instaladas y alguien dispuesto a lidiar con un traceback.

El profesional que trabaja en QGIS, la herramienta estándar en las alcaldías y en las consultoras pequeñas, se queda sin puerta de entrada. Logis existe para ocupar ese espacio: los 25 algoritmos entran en la Caja de herramientas de Procesos como cualquier otro proceso de QGIS, con capa de entrada, parámetros y capa de salida.

## La recolección de residuos es ruteo por arcos

La mayor parte de las herramientas de ruta disponibles resuelve un problema de visita a puntos: existe un conjunto de paradas con coordenadas conocidas y la pregunta es en qué orden visitarlas. Es la formulación del viajante de comercio y de sus variantes con capacidad, y describe bien una operación de entrega de encomiendas.

La recolección domiciliaria no funciona así. El camión no visita puntos, recorre la extensión de la vía: lo que hay que cubrir es la calle entera, y por los dos lados cuando hay contenedores en ambos. Modelar cada inmueble como una parada genera un problema demasiado grande para resolverse en un tiempo útil y, además, describe mal la operación real, en la que el vehículo avanza a baja velocidad con los recolectores acompañándolo a pie. La formulación adecuada es la de ruteo por arcos, que tiene tres casos clásicos, todos presentes en el complemento:

* **CPP (Problema del Cartero Chino):** recorrer todas las calles del sector al menos una vez, volviendo al punto de partida, con la menor distancia total. Sirve cuando toda la red del sector recibe recolección.
* **RPP (Problema del Cartero Rural):** solo un subconjunto de las calles necesita recolección, y las demás sirven apenas de paso. Es el caso más común, porque las vías sin domicilios, los tramos de carretera y las calles atendidas por otro sector no generan residuos.
* **CARP (Ruteo por Arcos con Capacidad):** el camión se llena antes de terminar el sector y necesita descargar. El recorrido deja de ser un circuito único y pasa a ser una secuencia de viajes, cada uno limitado por la capacidad del vehículo, con ida y vuelta al destino.

## Sectorizar, dimensionar la flota, medir lo que sobra

Trazar la ruta es el medio del trabajo, no el comienzo ni el final. El módulo cubre toda la cadena, y cada etapa es un algoritmo separado, encadenable en un modelo gráfico.

Todo empieza por la **estimación de generación**: a partir de la población o de los domicilios asociados a cada tramo y de una tasa de generación per cápita, el complemento distribuye la carga esperada sobre la red vial. Ese peso por arco alimenta todo lo demás.

Con la carga distribuida, la **sectorización** divide el municipio en sectores contiguos y equilibrados: cada sector recibe una porción parecida de residuos, y los tramos de un mismo sector se conectan entre sí, sin islas sueltas al otro lado de la ciudad. La contigüidad y el equilibrio tiran en direcciones opuestas, y el algoritmo expone el parámetro que arbitra entre ambos.

El **dimensionamiento de flota** convierte el volumen de cada sector en número de vehículos, considerando la capacidad útil del compactador, el número de viajes al destino por turno y la jornada disponible. La respuesta es cuántos camiones exige el diseño, que es la variable que aparece en el contrato de tercerización.

El ciclo se cierra con los indicadores. La **razón de deadhead** mide la fracción del recorrido hecha sin recolectar, que es costo puro de combustible y de horas de equipo. El **equilibrio entre sectores** muestra la dispersión de carga entre ellos. La **cobertura por sector** señala los tramos con generación que quedaron fuera de cualquier ruta. La **distancia al destino** mide cuánto paga cada sector para llegar al relleno sanitario o a la estación de transferencia. Un diseño de recolección solo puede compararse con otro cuando existen estos números.

## Los otros dos módulos

**Logística Urbana** trabaja a escala del municipio a partir de la red vial de OpenStreetMap, con el mismo pipeline de adquisición y limpieza que desarrollé en GisBR. Son ocho algoritmos de diagnóstico: densidad y conectividad de la red, circuitidad media, restricción de circulación de carga, densidad de demanda, accesibilidad gravitacional, intermediación de arcos y distancia de entrega. Es la capa que responde dónde la red ya es el cuello de botella, antes de trazar cualquier ruta.

**Logística Regional** sube de escala y usa datos oficiales: la base del SNV/DNIT, las mallas de geobr y las infraestructuras de datos espaciales estatales. Son tres indicadores de red carretera: densidad, porcentaje pavimentado e identificación de enlaces críticos, los tramos cuya remoción parte la red en dos.

Completan el conjunto cuatro algoritmos transversales: localización de instalaciones por p-mediana, MCLP y LSCP, y ruteo de vehículos con capacidad. Cada módulo tiene su panel en QGIS, pero los 25 algoritmos también están en la Caja de herramientas bajo el proveedor `logis`, lo que permite encadenarlos en un modelo gráfico y ejecutar el diagnóstico completo por lotes.

## Cero dependencias obligatorias

El complemento funciona con PyQGIS y la biblioteca estándar de Python, sin instalar nada. La construcción del grafo y los caminos mínimos usan las clases nativas de QGIS (`QgsGraph`, `QgsGraphBuilder` y `QgsGraphAnalyzer`), y las heurísticas están escritas en Python puro: Clarke-Wright y barrido para las rutas de vehículos, 2-opt para la mejora local, Teitz-Bart para la p-mediana y el emparejamiento de los vértices de grado impar, que es el paso que vuelve euleriano el grafo en el cartero chino.

La razón de esta elección es operativa. Instalar un paquete de Python en una máquina de alcaldía choca con usuarios sin privilegios de administrador, con proxies que bloquean PyPI y con políticas de TI que no hacen excepciones para un complemento. OR-Tools y pyarrow se siguen aprovechando cuando están presentes, con importación tardía y retorno automático a las heurísticas cuando no lo están: la instalación estándar de QGIS basta para ejecutar todo.

El flujo asume SIRGAS 2000 (EPSG:4674) en la entrada y en la salida, y la proyección métrica aparece solo en los cálculos intermedios de distancia y área, sin que el usuario tenga que administrarla.

## Cómo instalar

Por ser experimental, Logis exige un ajuste único en QGIS: en **Complementos > Administrar e instalar complementos > Configuración**, marque **Mostrar también los complementos experimentales**. Después busque **Logis** y haga clic en Instalar. La versión publicada requiere QGIS 3.16 o superior y funciona tanto en Qt5 como en Qt6.

La página oficial está en el [repositorio de complementos de QGIS](https://plugins.qgis.org/plugins/logis). La documentación, con la descripción de cada algoritmo y de sus parámetros, está en [logis.dcamargo.com.br](https://logis.dcamargo.com.br), y el código, bajo licencia GPL-3.0, está en [GitHub](https://github.com/d-camargo/logis).

Al tratarse de una versión experimental, la opinión de quienes lo usen vale más que cualquier prueba que yo haga solo: reportes de error, capas que rompieron un algoritmo o sugerencias de indicadores son bienvenidos en los issues del repositorio. También hay una [página del proyecto en el portafolio](/es/portfolio/logis.html), con el historial del desarrollo.
