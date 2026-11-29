---
layout: post
title: "GisBR: datos espaciales oficiales de Brasil directamente en QGIS"
lang: es
ref: gisbr-plugin-qgis-experimental
category: "Geoprocesamiento"
permalink: /es/2026/07/01/gisbr-plugin-qgis-experimental.html
image: /assets/images/posts/gisbr-cover.webp
---

GisBR, mi nuevo plugin para QGIS, fue aprobado en el repositorio oficial de complementos como versión experimental. Trae a QGIS el acceso "una línea → una capa" de los paquetes **geobr** y **censobr**, del IPEA, sin exigir que el usuario sepa programar en R o Python.

![Ícono del plugin GisBR](/assets/images/posts/gisbr-cover.webp)

## El problema que resuelve

Quien trabaja con análisis espacial en Brasil conoce la rutina: para armar un mapa municipal hay que navegar por el FTP del IBGE, ubicar la malla del año correcto, descargar el archivo comprimido, extraerlo y solo entonces cargarlo en QGIS. El paquete geobr resolvió esto de forma elegante para quienes usan R o Python: una función devuelve la capa lista. Pero buena parte de los profesionales de geoprocesamiento trabaja directamente en QGIS y quedaba fuera de ese flujo.

GisBR cierra esa brecha. Cada geografía de geobr se convierte en un algoritmo en la Caja de herramientas de procesamiento: el usuario elige el año, filtra por estado o código IBGE y recibe la capa cargada en el proyecto, ya en SIRGAS 2000 (EPSG:4674). El caso de uso que orienta el proyecto es el trabajo a **escala municipal**: reunir rápidamente las capas oficiales de un municipio para diagnóstico y planificación.

## Qué está disponible

La versión 0.2.0 incluye **55 algoritmos**, en dos fases. La Fase 1, con backend en GeoPackage (geobr v1.7.0), cubre 26 geografías organizadas en grupos:

* **División administrativa:** país, regiones, estados, mesorregiones, microrregiones, regiones intermedias e inmediatas, municipios y sedes municipales.
* **Censo:** sectores censales, áreas de ponderación, grilla estadística y barrios.
* **Urbano y metropolitano:** regiones metropolitanas, áreas urbanizadas, concentraciones urbanas y arreglos poblacionales.
* **Medio ambiente:** biomas, Amazonia Legal, semiárido, unidades de conservación, tierras indígenas y áreas de riesgo de desastre.
* **Sectoriales:** regiones de salud, establecimientos de salud y escuelas.

La Fase 2 agrega 28 algoritmos `read_*_v2` sobre el catálogo Parquet de geobr v2.0.0, con datos más recientes (hasta 2022/2025) y geografías que solo existen en la nueva versión, como **favelas, locales de votación y tierras quilombolas**. Completa el conjunto el algoritmo **join_censo**, que cruza los sectores censales de geobr con las tablas demográficas de censobr.

Cada algoritmo acepta los mismos parámetros: año (por defecto el más reciente), filtro por código IBGE o sigla de estado y la opción de geometría simplificada, que acelera el renderizado cuando la precisión del trazado no es crítica.

## Decisiones técnicas

Una decisión de diseño orientó el desarrollo: **cero dependencias externas**. El plugin usa únicamente la API nativa de QGIS/Qt y la biblioteca estándar de Python. Nada de geopandas, pandas ni requests. Esto elimina el paso de instalación de paquetes que suele bloquear a los usuarios menos técnicos y reduce el riesgo de conflictos con otros plugins. La única excepción es opcional: los algoritmos de la Fase 2 leen Parquet mediante el driver GDAL del propio QGIS y, si no está disponible, aceptan pyarrow como alternativa.

Las descargas van a una caché en disco, con respaldo automático: si el servidor del IPEA está fuera de servicio, el plugin busca los mismos archivos en un espejo en GitHub.

## Hacia dónde va el proyecto

El espejo de geobr es la base de algo más específico: GisBR está evolucionando hacia un **sistema de diagnóstico municipal** dirigido a ciudades que necesitan elaborar o revisar el Plan Director. La idea es elegir el municipio en un panel y recibir las bases oficiales (transporte, drenaje y saneamiento, demografía, medio ambiente, educación y salud) ya recortadas por el polígono municipal y organizadas en un GeoPackage. Es la automatización del trabajo que describí en el post sobre [lectura del territorio](/es/2026/06/24/leitura-do-territorio-plano-diretor.html). Esa capa todavía está en desarrollo y llegará en una versión futura.

## Cómo instalar

Por ser experimental, el plugin requiere un ajuste único: en QGIS, ve a **Complementos > Administrar e instalar complementos > Configuración** y marca **Mostrar también los complementos experimentales**. Luego busca **GisBR** y haz clic en Instalar.

El código es abierto (GPL) y está en [GitHub](https://github.com/d-camargo/gisbr). Los issues con reportes de problemas o sugerencias de nuevas geografías son bienvenidos. La página oficial del plugin está en el [repositorio de QGIS](https://plugins.qgis.org/plugins/gisbr/).
