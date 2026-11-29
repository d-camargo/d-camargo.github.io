---
layout: post
title: "Desire Lines 0.2.0: asignación AoN sobre redes Delaunay y mejoras de usabilidad en QGIS"
lang: es
ref: desire-lines-aon-delaunay-qgis
category: "Ingeniería de Transporte"
permalink: /es/2026/06/03/desire-lines-aon-delaunay-qgis.html
image: /assets/images/posts/desire_lines_v020.png
---

La nueva actualización del complemento Desire Lines (versión 0.2.0) incorpora herramientas de asignación de flujo y mejoras en la experiencia de uso. El principal destaque de la versión es la posibilidad de realizar asignaciones de tipo *All-or-Nothing* (Todo o Nada) en una red estructurada a partir de triangulaciones Delaunay, lo que ofrece una nueva capa de análisis espacial para ingenieros de transporte y planificadores urbanos.

![Concepto de Desire Lines y triangulación Delaunay en QGIS](/assets/images/posts/desire_lines_v020.png)

## Asignación AoN (Delaunay): enrutamiento por menor costo

La principal novedad de esta versión es la pestaña **AoN (Delaunay)**. Tradicionalmente, el complemento conectaba orígenes y destinos mediante líneas rectas simples. Ahora es capaz de:

1. Generar automáticamente una **red de conexiones basada en la Triangulación de Delaunay** a partir de los centroides de las zonas proporcionadas.
2. Asignar la demanda de la matriz Origen-Destino (O-D) sobre esa red recién creada, canalizando los flujos por los caminos de menor costo (menor distancia geométrica).

Este enfoque resulta adecuado para análisis preliminares de red cuando no se dispone de una malla vial completa digitalizada, y permite entender cómo se distribuye el tráfico estructuralmente por el territorio.

> El complemento también ofrece la opción **Split by direction**, que genera atributos separados para cada sentido del flujo (`flow_ab` y `flow_ba`), lo que facilita el análisis de asimetrías en los patrones de desplazamiento.

## Ejemplo práctico: matriz O-D de pasajeros de la RMSP

Para demostrar la asignación sobre redes Delaunay, el repositorio del complemento incluye el conjunto de datos de la **Matriz de Origen-Destino de pasajeros de la Región Metropolitana de São Paulo (RMSP)**.

Al cargar las zonas de tráfico paulistas y su matriz de viajes correspondiente, el complemento construye la malla de Delaunay y distribuye el flujo de viajes de forma automatizada. El procesamiento deja en evidencia los grandes ejes de desplazamiento de la metrópoli, con la fuerte demanda radial hacia el centro y los flujos de integración perimetral, de manera ligera y rápida, sin la complejidad de un grafo completo de calles.

![Matriz O-D de pasajeros de la Región Metropolitana de São Paulo con asignación Delaunay en QGIS](/assets/images/posts/Delaunay_matriz_od_saopaulo.png)

Los datos completos y las instrucciones para reproducir este mapa de flujo están disponibles en la [carpeta de ejemplos RMSP del repositorio oficial](https://github.com/d-camargo/desire_lines/tree/main/examples/RMSP).

## Automatización de los sistemas de referencia (CRS)

Para calcular caminos mínimos y distancias métricas con precisión, el complemento necesita operar en coordenadas proyectadas (métricas) y no geográficas (grados). La versión 0.2.0 automatiza este paso:

* **Detección automática de la zona UTM** local correspondiente a los datos ingresados.
* **Alternativa para áreas amplias**: si el análisis cubre una región muy extensa (que cruza varias zonas UTM), el complemento selecciona automáticamente la proyección **SIRGAS 2000 / Brazil Albers (EPSG:10857)**, que mantiene la consistencia métrica de los cálculos cartográficos en todo el territorio nacional.

## Flexibilidad en las entradas y validación en tiempo real

La usabilidad se ajustó para integrarse al flujo de trabajo de QGIS. Ahora cualquier capa activa en el panel del proyecto puede seleccionarse directamente en los menús desplegables de entrada del complemento, sin la obligación de trabajar solo con nombres de archivos específicos importados.

Además, el complemento realiza una **validación en tiempo real de las tablas de atributos** y comprueba que existan las columnas necesarias antes de iniciar el proceso de modelado. El archivo GeoPackage generado como salida también es totalmente configurable, con rutas de guardado claras y valores predeterminados seguros.

## Visualización simplificada con estilo graduado

El análisis visual de los resultados no requiere configuración manual: el complemento aplica por sí solo un estilo graduado basado en el algoritmo **Natural Breaks (Jenks)**. Al terminar el procesamiento, las capas generadas se colorean automáticamente según el volumen de flujo asignado, lo que resalta de inmediato los principales ejes de deseo y canales de tráfico. El estilo sigue siendo 100% editable desde el panel de simbología estándar de QGIS.

## Cómo instalar

La versión 0.2.0 del complemento está disponible para descarga e instalación manual:

1. Descarga el paquete comprimido `desirelines-0.2.0.zip` directamente del repositorio de versiones.
2. En QGIS, accede al menú **Complementos > Administrar e instalar complementos**.
3. Selecciona la opción **Instalar a partir de ZIP** y apunta al archivo descargado.

Para consultar el código fuente completo o seguir el desarrollo, visita el repositorio oficial de [Desire Lines en GitHub](https://github.com/d-camargo/desire_lines).
