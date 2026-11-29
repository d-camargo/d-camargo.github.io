---
layout: post
title: "SIG-Bus: lectura de GTFS e integración de demanda de pasajeros en QGIS"
lang: es
ref: sig-bus-gtfs-demanda-qgis
category: "Ingeniería de Transporte"
permalink: /es/2026/06/16/sig-bus-gtfs-demanda-qgis.html
image: /assets/images/posts/sig_bus_mapa_carga.png
---

SIG-Bus tiene un objetivo bien delimitado: leer feeds GTFS dentro de QGIS, cruzarlos con los datos de embarque por parada y entregar informes sintéticos por línea, todo sin dependencias externas además del propio QGIS. El proyecto nació como PIBIC en el CEFET-MG en 2020 (con la postulación a la convocatoria en 2019) y fue presentado en la Semana de Ciencia y Tecnología de 2025.

![SIG-Bus: mapa de carga de pasajeros por tramo en QGIS](/assets/images/posts/sig_bus_mapa_carga.png)

## El problema de integración

QGIS no ofrece soporte nativo para GTFS más allá de la lectura básica de geometrías. Analizar una red de autobuses exige cruzar tres informaciones que viven en fuentes distintas: la geometría de las rutas, los horarios programados y la demanda real de pasajeros. Sin una herramienta dedicada, reunir todo eso es un trabajo manual y repetitivo.

Los datos de embarque están disponibles en el [portal de datos abiertos del Ayuntamiento de Belo Horizonte](https://dados.pbh.gov.br/dataset/estimativa-de-embarque-nos-pontos-de-parada), en formato CSV con coordenadas y códigos de línea propios. Esos identificadores no coinciden directamente con los del feed GTFS. Construir ese vínculo espacial de forma confiable, sin generar asociaciones incorrectas con rutas paralelas, fue el núcleo técnico del trabajo.

## Cómo funciona el plugin

SIG-Bus organiza el flujo en seis etapas secuenciales:

1. **Verificación del GTFS:** valida la integridad del feed y genera calendarios sintéticos cuando falta el archivo `calendar.txt`.
2. **Importación GTFS:** convierte los archivos a GeoPackage, creando capas espaciales de paradas, geometrías de ruta y viajes, con índices optimizados para consulta.
3. **Importación de la demanda:** carga el CSV de embarques y vincula los puntos de demanda a las paradas GTFS mediante unión espacial, restringida al patrón de servicio dominante de la línea para evitar falsos positivos.
4. **Selección de ruta y período:** el usuario elige la línea y el intervalo horario (día completo u hora específica, de 0 h a 23 h).
5. **Asignación de demanda:** genera la capa `tramos_demanda` con carga acumulada y conteo de viajes por tramo.
6. **Visualización:** se aplican automáticamente estilos graduados que destacan los tramos de mayor volumen.

## La capa de horarios por parada

Al filtrar una línea, el plugin genera automáticamente la capa **`horarios_paradas`**, una capa de puntos con los horarios de todos los viajes de la ruta seleccionada.

Para cada parada, la capa registra:

- `arrival_time` y `departure_time`
- `stop_sequence` y `stop_name`
- `trip_id`, `shape_id` y `direction_id`

La capa se construye mediante una unión directa entre las tablas `stop_times`, `trips` y `stops` en la base GeoPackage, indexada por `trip_id`. Con ella es posible visualizar la distribución de los servicios a lo largo del día, identificar paradas con intervalos irregulares o comprobar la cobertura horaria de una línea específica.

> Como todas las capas de SIG-Bus, `horarios_paradas` está basada en memoria y debe regenerarse después de reabrir QGIS.

## Asignación de demanda por tramo

La capa `tramos_demanda` es el principal producto analítico del plugin. La carga en cada tramo se calcula por **conservación de flujo**: los embarques en la parada *i* se suman a la carga del tramo anterior.

Como los datos de billetaje registran solo embarques, sin desembarques, el método asume que todos los pasajeros descienden en la parada final. Esto produce un **límite superior de la ocupación real**, adecuado para:

- Comparación relativa entre tramos de una misma línea
- Identificación de los segmentos más cargados por período
- Análisis de la distribución horaria de la demanda

El archivo `METHODS.md` del repositorio detalla las hipótesis, los casos límite y las recomendaciones de interpretación.

## Semana C&T 2025 y el estado actual

El proyecto fue presentado en la Semana de Ciencia y Tecnología del CEFET-MG en 2025. Después de esa versión se incorporaron dos adiciones: **categorización de los tramos por clúster de demanda**, con aplicación automática de estilos graduados, y **generación de un informe en PDF** con dos mapas (carga acumulada y agrupación por clúster) superpuestos a la geometría de la ruta.

El repositorio completo está en [GitHub](https://github.com/d-camargo/sig-bus). Todas las pruebas se hicieron con el feed GTFS real de la ciudad de Belo Horizonte, y el archivo `docs/gtfsfiles.zip` incluye esos mismos datos para quien quiera reproducir los análisis.

Si quieres probar el plugin y no tienes el archivo a mano, puedo enviar el `.zip` directamente. Basta con pedirlo por correo electrónico ([eng.dcamargo@outlook.com.br](mailto:eng.dcamargo@outlook.com.br)) o por [WhatsApp](https://wa.me/553135653353) (+55 31 3565-3353).
