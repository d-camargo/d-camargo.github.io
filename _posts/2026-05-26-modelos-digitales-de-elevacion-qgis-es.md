---
layout: post
title: "Modelo Digital de Elevación (MDE): qué es y cómo usarlo en QGIS"
description: "Qué es un Modelo Digital de Elevación (MDE), la diferencia entre DSM y DTM, dónde descargar datos SRTM y cómo generar mapas de pendiente en QGIS."
lang: es
ref: modelos-digitais-de-elevacao-qgis
category: "Geoprocesamiento"
permalink: /es/2026/05/26/modelos-digitales-de-elevacion-qgis.html
image: /assets/images/dem_cover.png
---

El **Modelo Digital de Elevación (MDE o DEM, *Digital Elevation Model*)** es la representación digital continua de las altitudes de la superficie de la Tierra. En la ingeniería civil, la ingeniería ambiental y la planificación urbana, funciona como la base de datos fundamental para los análisis topográficos y el modelado espacial.

![Representación 3D de un Modelo Digital de Elevación](/assets/images/dem_cover.png)

Estructurado en formato de cuadrícula (*raster*), cada celda o píxel de un MDE almacena un valor específico de elevación respecto al nivel del mar. A partir de esa matriz es posible derivar una serie de productos esenciales para proyectos de infraestructura.

En este artículo explicaremos las diferencias entre los modelos de superficie y de terreno, presentaremos las principales fuentes de datos globales y mostraremos cómo descargar y procesar estos archivos de forma gratuita con QGIS.

## DSM x DTM: ¿cuál es la diferencia?

Dentro de la ingeniería y el geoprocesamiento, el MDE se divide en dos variantes esenciales:

*   **Modelo Digital de Superficie (MDS o DSM, *Digital Surface Model*):** Representa la elevación del suelo sumada a todos los elementos naturales y artificiales que hay sobre él, como copas de árboles, bosques y edificios. Es el retrato de todo lo que está "por encima".
*   **Modelo Digital de Terreno (MDT o DTM, *Digital Terrain Model*):** Representa estrictamente la topografía del suelo desnudo, con la eliminación digital de todos los objetos y estructuras que se encuentran sobre la superficie.

![Ilustración que muestra la diferencia entre el Modelo Digital de Superficie y el Modelo Digital de Terreno](/assets/images/dsm_dtm_concept.png)

En la práctica de la ingeniería, los MDT (o DTM) son la base de los cálculos topográficos: permiten extraer mapas de pendiente, modelar patrones de escorrentía, visualizar el terreno en 3D, analizar cuencas hidrográficas y estimar volúmenes de corte y relleno en obras de infraestructura.

### ¿Cómo logra el LiDAR "eliminar" la vegetación para crear el MDT (DTM)?

La clave del MDT suele estar en la tecnología **LiDAR** (*Light Detection and Ranging*). El LiDAR puede eliminar la vegetación digitalmente gracias a su capacidad de generar múltiples retornos a partir de un único pulso láser.

Cuando el sensor emite luz sobre un bosque, parte del haz láser golpea las hojas y ramas y regresa de inmediato (primeros retornos). Sin embargo, otra parte de esa luz logra pasar por los espacios de la vegetación hasta alcanzar el suelo desnudo (último retorno). El sistema registra todos esos retornos en fracciones de segundo y crea una nube de puntos 3D muy detallada. Después, un software filtra esa nube y separa los árboles y las construcciones del suelo. Al descartar la vegetación, queda únicamente la topografía real del terreno (MDT).

## ¿Dónde encontrar datos de elevación?

Las principales fuentes de datos combinan misiones satelitales de amplia cobertura con tecnologías recientes de escaneo láser de alta precisión.

**Fuentes globales gratuitas (las más tradicionales):**
*   **SRTM (*Shuttle Radar Topography Mission*):** Levantado en el año 2000 mediante interferometría de radar (con dos antenas a bordo de un transbordador espacial). Es la base más popular del mundo y ofrece modelos de elevación gratuitos con resoluciones de 30 m y 90 m.
*   **ASTER GDEM y ALOS (AW3D30):** Utilizan sensores ópticos para capturar pares de imágenes estéreo (imágenes del mismo lugar desde ángulos distintos) y calcular la elevación. Ofrecen datos gratuitos con resolución de 30 m.

**Fuentes de alta precisión (las más recientes):**
*   **LiDAR y drones:** El levantamiento se realiza con aviones, helicópteros o drones. Satélites de radar recientes, como el TanDEM-X, también proporcionan resoluciones muy altas (cerca de 12 metros) a escala global. A nivel local, los drones con cámaras de alta resolución o sensores LiDAR ligeros se utilizan cada vez más para obtener modelos exactos de obras. Es posible encontrar datos LiDAR y MDT gratuitos en plataformas como **OpenTopography**.

## Tutorial: descargar y preparar datos en QGIS

Para trabajar con estos datos en la práctica, QGIS es una buena opción: es gratuito, de código abierto y lee los formatos de MDE más comunes.

### 1. Cómo descargar datos SRTM desde OpenTopography en QGIS

La forma más práctica de obtener datos gratuitos es mediante complementos:
1. **Instalación del complemento:** Vaya a *Complementos > Administrar e instalar complementos*. Busque "OpenTopography DEM Downloader" e instálelo.
2. **Creación de la clave API:** Cree una cuenta gratuita en el portal de [OpenTopography](https://portal.opentopography.org). En la sección *API Key*, solicite su clave y copie el código.
3. **Selección del área:** En QGIS, acerque el mapa (zoom) a su área de interés.
4. **Descarga:** Abra el complemento, seleccione el tipo de DEM (como SRTM), defina la extensión haciendo clic en "Use Map Canvas Extent", pegue su clave API y haga clic en *Run*. (Límite máximo del área: 4.050.000 km²).

### 2. Recortar y reproyectar su DEM

Antes de analizar, es fundamental preparar el dato espacial:
*   **Reproyectar (Warp):** Vaya a *Ráster > Proyecciones > Reproyectar (Warp)*. Seleccione el MDE, elija el sistema de coordenadas (CRS) de destino (como SIRGAS 2000 UTM) e ingrese "-9999" en el campo "Sin datos" (NoData). Ejecute.
*   **Recortar (Clip):** Con un polígono de su área de estudio, vaya a *Ráster > Extracción > Recortar ráster por capa de máscara*. Seleccione el MDE reproyectado, la capa de máscara y ejecute.

## Generar y utilizar mapas de pendiente (Slope)

Con el MDE listo, podemos extraer el mapa de pendiente, que indica la inclinación del terreno (el ángulo formado entre la superficie y un plano horizontal). Por lo general se expresa en grados (0° a 90°) o en porcentaje.

**Cómo generarlo en QGIS:**
Vaya a *Ráster > Análisis > Pendiente (Slope)*. Seleccione su MDE como archivo de entrada, elija dónde guardar el resultado y ejecute.

**Aplicaciones prácticas en ingeniería:**
*   **Análisis de estabilidad:** Identificar laderas empinadas con riesgo de deslizamientos.
*   **Modelado hidrológico:** Prever patrones de escorrentía y mapear zonas de inundación.
*   **Planificación del uso del suelo:** Localizar áreas planas adecuadas para construir, reduciendo los costos de movimiento de tierras.

### Clasificar pendientes con la Calculadora Ráster

Para facilitar la lectura, solemos agrupar los ángulos en "clases" temáticas. En la **Calculadora Ráster** (*Ráster > Calculadora Ráster*) usamos pruebas lógicas.

Por ejemplo, para clasificar pendientes de hasta 10° (Clase 1 - Adecuado) y mayores de 10° (Clase 2 - Inadecuado), la fórmula sería:
`("Slope@1" <= 10) * 1 + ("Slope@1" > 10) * 2`

### Identificación de áreas de riesgo

El mapa de pendiente alcanza su máximo potencial cuando se cruza con otras capas de información ambiental (uso del suelo, geología, índices pluviométricos):
*   **Riesgo de deslizamientos:** Áreas con pendiente pronunciada + suelos inestables + falta de vegetación.
*   **Riesgo de inundaciones:** Áreas de pendiente muy baja (llanuras) + proximidad a ríos.

El resultado es un **mapa de zonificación de riesgo**, vital para evitar construcciones en lugares peligrosos y planificar medidas de contención.

---
**Referencias bibliográficas:**
*   Ramdani, Fatwa. *Exploring the Earth with QGIS: A Guide to Using Satellite Imagery at Its Full Potential* (Springer, 2023).
*   Garg, P.K. *Remote Sensing. Theory and Applications* (Mercury Learning and Information, 2024).
