---
layout: post
title: "GisBR 0.4.3: certificados SSL para instalaciones nuevas de Windows/OSGeo4W"
lang: es
ref: gisbr-0-4-3-ssl-certificados
category: "Geoprocesamiento"
permalink: /es/2026/07/28/gisbr-0-4-3-ssl-certificados.html
image: /assets/images/posts/gisbr-ssl-certificados.webp
---

Alguien instala QGIS desde cero con OSGeo4W, abre GisBR e intenta descargar cualquier capa oficial. La respuesta es `unable to find issuer certificate`. No hay falta de internet ni inestabilidad del servidor: la causa es la cadena de confianza SSL que el Windows recién instalado no reconoce. La 0.4.3 cierra esa brecha, pero es la tercera corrección de infraestructura desde la 0.3.2, y vale la pena contar las tres.

![Cadena de certificados cerrando el eslabón sobre capas de mapa](/assets/images/posts/gisbr-ssl-certificados.webp)

## Dos correcciones silenciosas: 0.4.0 y 0.4.1

Después de la 0.3.2, publicada sin la etiqueta experimental, llegaron dos versiones que no generaron un post propio porque eran puntuales. La 0.4.0 declaró compatibilidad explícita con QGIS 4.x. La 0.4.1 corrigió un error más sutil: la búsqueda del directorio de caché usaba el enum `QStandardPaths.CacheLocation` sin ámbito, lo que falla en PyQt6 y hacía caer la lista de municipios con el error genérico "catálogo de geobr no disponible". El mismo problema afectaba la comprobación de errores de red de Overpass. Las dos correcciones consistieron en acotar el enum correctamente, además de hacer que el mensaje de error del catálogo muestre la excepción real y que la ruta de caché recurra al CSV sin conexión incluido en el complemento, en lugar de abortar.

## El SSL que solo cubría la mitad de los casos

Desde la 0.3.0, GisBR ya incluía la cadena de certificados del IPEA para sortear fallos de SSL en Windows, pero esa inyección estaba atada al descargador de geobr. Tenía sentido mientras la única fuente HTTPS propia del complemento era el IPEA. El problema es que el diagnóstico municipal ya consulta bastantes más servicios: WFS y ArcGIS REST de fuentes como SICAR, ANA/SNIRH, INDE, SGB e IBAMA, la API Overpass de OSM y el basemap satelital. En instalaciones nuevas de OSGeo4W, sin los certificados raíz que acumula una instalación de sistema más antigua, cada uno de esos servicios podía fallar con el mismo error de cadena de certificado, y ninguno tenía el fallback que solo existía para el IPEA.

La 0.4.3 traslada esa lógica a un módulo único, `core/ssl_support.py`, y aplica la misma inyección de certificados a los conectores WFS, ArcGIS REST y Overpass, además de la configuración SSL predeterminada que usa el basemap XYZ. El complemento ahora incluye las raíces autofirmadas usadas por el espejo en GitHub, SICAR, ANA/SNIRH, INDE, SGB, IBAMA, Overpass y el basemap satelital, todas en un solo lugar en vez de repartidas por el código.

Importante: los certificados se agregan como anclas de confianza adicionales, no como una forma de eludir la verificación. Ninguna configuración de verificación se relaja; el complemento simplemente pasa a reconocer cadenas que el Windows recién instalado todavía no conoce. Y cuando una solicitud falla de todos modos, el mensaje de error ahora incluye el host y la excepción original, y ya no un aviso genérico de "error de conexión".

La 0.4.3 ya está disponible en el repositorio oficial de complementos de QGIS. El código es GPL-3.0 y está en [GitHub](https://github.com/d-camargo/gisbr). Si instalas GisBR en una máquina nueva y aun así ves un error de certificado en algún servicio, abre un issue con el host que falló: es probable que falte alguna raíz en ese módulo.
