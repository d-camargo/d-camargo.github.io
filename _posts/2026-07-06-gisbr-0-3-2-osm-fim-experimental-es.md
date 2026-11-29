---
layout: post
title: "GisBR 0.3.2: malla vial de OSM y el fin de la etiqueta experimental"
lang: es
ref: gisbr-0-3-2-osm-fim-experimental
category: "Geoprocesamiento"
permalink: /es/2026/07/06/gisbr-0-3-2-osm-fim-experimental.html
image: /assets/images/posts/gisbr-osm-belem.webp
---

Hace unos dos años conversé con el profesor Xuesong (Simon) Zhou, de la Arizona State University, uno de los autores de [osm2gmns](https://github.com/jiawlu/OSM2GMNS), una herramienta que transforma datos de OpenStreetMap en redes de transporte listas para modelar. Dos años después, esa mecánica de enlaces y nodos llega a mi plugin: la versión 0.3.2 de GisBR descarga la malla vial de cualquier municipio brasileño directamente desde OSM. Y es la primera versión publicada sin la etiqueta **experimental** en el repositorio oficial de QGIS.

![Malla vial de OpenStreetMap descargada por GisBR sobre el límite municipal de Belém (PA), en QGIS](/assets/images/posts/gisbr-osm-belem.webp)

## La fuente que faltaba: la red de circulación

El diagnóstico municipal de GisBR ya reunía 29 fuentes oficiales en 8 ejes (transporte, saneamiento, demografía, medio ambiente, educación, salud, urbano y político-administrativo), todo guardado en un GeoPackage local. Se podía mapear casi todo de un municipio, menos sus calles. Para quien trabaja en planificación de transporte, es una ausencia difícil de justificar.

La 0.3.2 cierra esa brecha. El plugin consulta la API Overpass de OpenStreetMap, descarga las vías del municipio elegido y arma dos capas con topología mínima: **enlaces** (tramos de vía) y **nodos** (las conexiones entre ellos). No es un volcado de geometrías sueltas: es una red, en el sentido que usa el modelado de transporte.

> **Aviso:** las vías provienen de OpenStreetMap, una base cartográfica colaborativa, alimentada por mapeadores voluntarios. La cobertura y el nivel de detalle varían de un municipio a otro: donde la comunidad local es activa, la malla es rica; donde no lo es, pueden faltar vías o atributos. Revisa el resultado antes de usarlo en un análisis.

La mecánica de este armado tiene un origen declarado. osm2gmns, de Jiawei Lu y del profesor Zhou, convierte extractos de OSM en redes en formato GMNS (General Modeling Network Specification), la especificación abierta que la comunidad de modelado viene adoptando para describir redes mediante archivos de nodos y enlaces. GisBR aplica esa misma lógica dentro de QGIS: en lugar de CSV, el resultado se convierte en capas del GeoPackage del diagnóstico, en SIRGAS 2000 (EPSG:4674), listas para los 55 algoritmos de Processing del plugin.

El comportamiento sigue la regla de las fuentes WFS y ArcGIS que ya existían: si la capa ya está en el GeoPackage, se omite la descarga. Quien quiera volver a descargar marca la casilla "Actualizar bases ya descargadas". Nada de solicitudes repetidas a Overpass por descuido, que es exactamente el tipo de uso que agota la cuota de un servidor público.

## El bug del timeout que nunca llegaba

En medio de este trabajo apareció el bug más molesto de la versión, y no estaba en el código nuevo. La función que arma la consulta Overpass recibía un timeout configurable por fuente, pero el valor se perdía en el camino y nunca se aplicaba a la solicitud. Funcionaba cuando el servidor estaba bien. Fallaba cuando estaba mal.

La 0.3.2 cierra el circuito y, de paso, el manejo de errores quedó más honesto: un error de red se informa como error de red, y una respuesta que no es JSON válido se convierte en una excepción propia (`OverpassError`) con un mensaje legible, en lugar de un traceback críptico en medio del panel.

## El SSL de Windows

Desde la 0.3.0, algunos usuarios de Windows veían fallar la carga de los metadatos del IPEA con un error de certificado SSL. En Linux, nada. En el QGIS de Windows, la validación de la cadena fallaba. La solución de la 0.3.2: el plugin ahora incluye la cadena de certificados del servidor del IPEA (`core/certs/ipea_chain.pem`) y usa un respaldo seguro cuando la validación estándar del sistema falla. Sin desactivar la verificación de certificados, sin pedirle al usuario que toque la configuración de QGIS.

Era el último punto que me detenía antes de quitar la etiqueta experimental. No tenía sentido promover un plugin que fallaba en la plataforma donde está la mayoría de los usuarios de QGIS.

La 0.3.2 ya está disponible en el repositorio oficial de complementos de QGIS (ahora sin necesidad de habilitar la opción de complementos experimentales). El código es GPL-3.0 y está en [GitHub](https://github.com/d-camargo/gisbr). Si la malla de tu municipio sale extraña, abre un issue: la red vial de OSM tiene calidad desigual en Brasil, y los casos reales son lo que calibra la herramienta.
