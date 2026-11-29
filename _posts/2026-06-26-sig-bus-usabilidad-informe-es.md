---
layout: post
title: "SIG-Bus: de la interfaz al informe en PDF"
lang: es
ref: sig-bus-usabilidade-relatorio
category: "Ingeniería de Transporte"
permalink: /es/2026/06/26/sig-bus-usabilidad-informe.html
image: /assets/images/posts/sigbus01/1.png
---

La interfaz de SIG-Bus es contenida por decisión: cada botón corresponde a una etapa del flujo de análisis, y ningún campo pide una información que el plugin pueda derivar por sí solo. El resultado es un panel con pocas acciones, todas en orden.

![Pantalla de entrada de datos de SIG-Bus en QGIS](/assets/images/posts/sigbus01/1.png)

En la imagen anterior se presenta la pantalla de entrada de datos, tanto para los archivos GTFS como para los archivos de demanda. El caso usado como ejemplo es el del municipio de Belo Horizonte, y los datos están disponibles en los siguientes enlaces:

1. [GTFS](https://dados.pbh.gov.br/dataset/gtfs)
2. [Demanda por parada](https://dados.pbh.gov.br/dataset/estimativa-de-embarque-nos-pontos-de-parada-anterior)

El botón **Reconectar GeoPackage** se usa cuando ya existe un proyecto de QGIS con todas las capas y basta reconectar con el plugin para rehacer los filtros.

## La organización en dos pestañas

La interfaz está dividida en **Entrada de Datos** y **Análisis**. La división refleja una asimetría real en el trabajo: preparar los datos se hace una vez por análisis; filtrar la línea, asignar y exportar es donde el usuario repite ciclos hasta llegar al recorte que necesita.

La pestaña de **Entrada de Datos** tiene tres acciones en secuencia:

1. **Verificar GTFS:** valida el feed y, cuando es necesario, sintetiza el `calendar.txt`. Muchos feeds no traen ese archivo en el formato convencional; usan el modo por excepción (`calendar_dates`), registrando cada fecha de operación individualmente. El plugin detecta el caso y produce un calendario semanal derivado de las fechas reales de operación, guardado como `gtfs_corrigido.zip`.
2. **Cargar GTFS:** convierte los archivos a un GeoPackage (`feed.gpkg`) y agrega las capas al proyecto. La carga se ejecuta en un hilo en segundo plano (`QgsTask`) para no congelar la interfaz durante la lectura del `stop_times.txt`, que en el feed de Belo Horizonte pesa 136 MB.
3. **Insertar CSV de Demanda:** importa los datos de embarque por parada del SIU de BHTrans y los almacena en un segundo GeoPackage (`sigt.gpkg`).

La elección del GeoPackage como formato de almacenamiento fue deliberada. A diferencia de las capas temporales o los shapefiles, el `.gpkg` persiste entre sesiones y puede inspeccionarse con cualquier herramienta SQLite, lo que simplifica la depuración y hace que el dato pueda ser explorado por otros sistemas.

![Pantalla de análisis de SIG-Bus en QGIS](/assets/images/posts/sigbus01/2.png)

La pestaña **Análisis** concentra los pasos de procesamiento: elegir la línea, definir el período, asignar la demanda y generar el informe.

## Filtrar y asignar

En la pestaña **Análisis**, el usuario indica el `route_short_name` de la línea (ej.: `101`) y elige el intervalo de tiempo (día completo o una hora específica, 0h–23h). Al confirmar, ocurren tres operaciones en paralelo:

- El trazado de la línea se resalta en la capa `shapes` mediante un filtro de subconjunto.
- La demanda se filtra para esa línea en la capa `dados_demanda`.
- La capa `horarios_paradas` se construye en segundo plano: une `stop_times`, `trips` y `stops` para mostrar los horarios de salida y llegada de todos los viajes de la línea.

![Mapa con los puntos de demanda filtrados para la línea seleccionada](/assets/images/posts/sigbus01/3.png)

En el mapa anterior, solo los puntos de embarque de la línea seleccionada permanecen visibles, sobre el trazado resaltado de la ruta.

**Asignar Demanda** genera la capa `tramos_demanda`: un segmento por cada par de paradas consecutivas, con los campos `embarques`, `passageiros_acum` y `n_viagens`. La carga se calcula por acumulación: los embarques en la parada *i* se suman al total de las paradas anteriores. Como el CSV del SIU registra únicamente embarques, sin desembarques, el resultado es un **límite superior de la carga real**, adecuado para comparar tramos de una misma línea e identificar los segmentos de mayor volumen.

![Ventana del plugin después de aplicar la asignación de demanda](/assets/images/posts/sigbus01/4.png)

Un detalle de implementación relevante: los puntos del SIU no tienen `stop_id`. La asociación con las paradas GTFS se hace por proximidad geográfica, pero el conjunto de candidatas se restringe a las paradas del **shape dominante** de la línea y el sentido seleccionados, lo que evita que la unión espacial capture paradas de rutas paralelas en el mismo corredor.

![Zoom en el trazado: el grosor de la línea crece con la carga acumulada por tramo](/assets/images/posts/sigbus01/5.png)

La simbología graduada se aplica automáticamente. Con el zoom sobre el trazado, la lectura es inmediata: el grosor de cada tramo crece con la carga acumulada, lo que hace visible dónde la línea transporta más pasajeros.

## El informe PDF

El botón **Generar Informe** exporta un PDF en A4 apaisado, con una página por sentido. Cada página tiene tres elementos:

- **Mapa de carga:** simbología graduada en `passageiros_acum`, superpuesta al trazado de la línea.
- **Mapa de clusters:** agrupamiento K-means de las paradas de embarque, generado con `native:kmeansclustering` de QGIS, con simbología por cluster.
- **Gráfico de barras:** embarques por parada, dibujado directamente con `QPainter` y `QImage`. matplotlib no está disponible en la instalación estándar de QGIS, por lo que el gráfico se produce con la API gráfica de Qt.

El informe usa `QgsPrintLayout`, la API de impresión nativa de QGIS. Esta elección mantiene la coherencia con el resto del plugin (sin dependencias externas) e integra los mapas ya renderizados en el proyecto, con escala y simbología incluidas.

---

El [post anterior de esta serie](https://www.dcamargo.com.br/es/2026/06/16/sig-bus-gtfs-demanda-qgis.html) detalla el modelo de asignación de demanda y las decisiones de estructura de datos. La próxima parte cubrirá el Diagrama de Bloques, la herramienta de asignación de flota del plugin.

El repositorio está disponible en [GitHub](https://github.com/d-camargo/sig-bus). El feed GTFS de Belo Horizonte para reproducir los análisis está en `docs/gtfsfiles.zip`.
