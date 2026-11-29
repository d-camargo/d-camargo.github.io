---
layout: post
title: "Desire Lines 0.3.2: interfaz en portugués y compatibilidad con QGIS 4.x (Qt6)"
lang: es
ref: desire-lines-pt-br-qt6-qgis4
category: "Ingeniería de Transporte"
permalink: /es/2026/07/14/desire-lines-pt-br-qt6-qgis4.html
image: /assets/images/desire_lines_flow_map.png
---

El complemento Desire Lines recibió dos actualizaciones que cambian quién puede usarlo y dónde. La interfaz ahora está traducida al portugués y el mismo paquete pasó a funcionar tanto en QGIS 3.x como en QGIS 4.x, que migró de Qt5 a Qt6.

![Mapa de flujo con Desire Lines](/assets/images/desire_lines_flow_map.png)

## Interfaz en portugués

Las 42 cadenas de la interfaz (etiquetas, mensajes de error, sugerencias de campo) fueron traducidas al portugués de Brasil. No hay nada que configurar: el complemento sigue el idioma definido en el propio QGIS. Quien ya usa QGIS en portugués ve Desire Lines en portugués automáticamente; quien prefiere inglés sigue viendo la interfaz original, sin ninguna opción extra que buscar en los menús.

## Compatibilidad con QGIS 4.x (Qt6)

QGIS 4 cambió su base gráfica de Qt5 a Qt6, lo que rompe los complementos que dependen de enums sin ámbito de PyQt (la forma antigua de referenciar constantes de la biblioteca gráfica). Desire Lines fue ajustado para usar la sintaxis con ámbito, compatible con las dos versiones de Qt, y se eliminó el archivo de recursos gráficos que cargaba PyQt5 de forma fija.

El resultado es un único código fuente que pasa la suite de pruebas tanto en QGIS 3.44 (Qt5) como en QGIS 4.2 (Qt6), sin compilaciones separadas para cada versión.

## Detrás de escena del empaquetado

Dos correcciones silenciosas, pero relevantes para quien instala desde el repositorio oficial:

* **La traducción realmente va en el paquete.** El archivo compilado de la traducción (`.qm`) estaba fuera del control de versiones por error, así que los zips publicados nunca contenían la interfaz en portugués, aunque las cadenas ya estuvieran traducidas.
* **El paquete se redujo de ~14 MB a ~200 KB.** La carpeta de ejemplos (datos de demostración de la RMSP) y las pruebas automatizadas salieron del zip publicado; siguen disponibles en el repositorio de GitHub para quien quiera reproducirlas.

## Cómo actualizar

En QGIS, accede a **Complementos > Administrar e instalar complementos**, localiza **Desire Lines** y aplica la actualización disponible. Quien instala por primera vez encuentra el complemento por el mismo camino, ya en la versión 0.3.2.

Para seguir el desarrollo o reportar problemas, el código fuente está en el [repositorio oficial de Desire Lines en GitHub](https://github.com/d-camargo/desire_lines).
