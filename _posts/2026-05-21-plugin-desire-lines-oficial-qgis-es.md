---
layout: post
title: "Plugin Desire Lines disponible en el repositorio oficial de QGIS"
lang: es
ref: plugin-desire-lines-oficial-qgis
category: "Ingeniería de Transporte"
permalink: /es/2026/05/21/plugin-desire-lines-oficial-qgis.html
image: /assets/images/desire_lines_flow_map.png
---

El plugin Desire Lines ahora forma parte del repositorio oficial de complementos de QGIS. La aprobación facilita la instalación directa desde el gestor del software, sin necesidad de descargar archivos externos.

![Mapa de flujo con Desire Lines](/assets/images/desire_lines_flow_map.png)

## Actualizaciones de la versión

La inclusión en el repositorio oficial viene acompañada de mejoras técnicas en el plugin:

* **Corrección de errores:** se resolvieron las fallas reportadas en la versión inicial.
* **Estabilidad:** ajustes internos mejoraron el rendimiento en el renderizado de las geometrías de flujo.

## Funcionalidad: líneas de deseo

Desire Lines está dirigido a profesionales de movilidad urbana, logística y análisis espacial que trabajan con matrices de desplazamiento. La herramienta convierte datos tabulares en geometrías visuales que conectan puntos de origen y destino.

Es importante destacar que el plugin genera **líneas rectas de deseo (desire lines)**, y no rutas basadas en la red vial. Ilustra el volumen y la dirección del flujo, e indica la intención de movimiento en el territorio. Esta abstracción es útil para análisis de demanda de transporte, patrones de migración y distribución.

## Material de apoyo

Para profundizar la comprensión práctica y teórica del análisis de flujos, publiqué dos artículos detallados en Medium:

1. [**Você sabe o que é uma matriz O-D?**](https://medium.com/@eng.diegocamargo/você-sabe-o-que-é-uma-matriz-o-d-7b66a922018d): conceptos fundamentales sobre las matrices de origen y destino y su papel en la planificación (en portugués).
2. [**Mapa de fluxo no QGIS com DesireLines**](https://medium.com/@eng.diegocamargo/mapa-de-fluxo-no-qgis-com-desirelines-49591953c173): tutorial paso a paso sobre cómo generar mapas de flujo con la herramienta (en portugués).

## Cómo instalar

En QGIS, abre el menú **Complementos > Administrar e instalar complementos**, busca **Desire Lines** y haz clic en Instalar.

Para consultar información adicional o reportar problemas, visita la [página oficial del plugin en el repositorio de QGIS](https://plugins.qgis.org/plugins/desire_lines/).
