---
layout: post
title: "GisBR: redes de transporte listas para enrutamiento y asignación en QGIS"
lang: es
ref: gisbr-redes-transporte-roteamento-alocacao
category: "Ingeniería de Transporte"
image: /assets/images/posts/gisbr-redes-transporte.webp
permalink: /es/2026/10/17/gisbr-redes-de-transporte-enrutamiento-asignacion.html
---

Para empezar un modelo de red de transporte, el camino habitual es descargar el SNV del DNIT (el organismo federal de carreteras de Brasil; SNV es el sistema nacional de carreteras), un shapefile del DER (los departamentos estatales de carreteras) y un extracto de OSM, cada uno en su formato, en su sistema de coordenadas y sin ningún nodo en común. Solo después de reproyectar y unir todo se puede enrutar, y aún queda un riesgo: en Minas Gerais, 414 de los 945 tramos del DNIT están marcados como `PLA`, una carretera planificada que produciría una ruta falsa.

![Malla vial en líneas doradas que pasa de tramos sueltos, a la izquierda, a una red conectada con flujo de luz, a la derecha](/assets/images/posts/gisbr-redes-transporte.webp)

## El trabajo que viene antes del modelo

El enrutamiento y la asignación de tráfico presuponen un grafo: arcos que terminan en nodos, nodos compartidos entre arcos vecinos, atributos de velocidad y longitud. Los datos de origen no llegan así. Cada fuente tiene su geometría, su CRS y su criterio de segmentación, y los extremos de líneas que deberían encontrarse quedan a pocos metros uno del otro, sin tocarse.

Hay además duplicidad. En Contagem, el DNIT repite la geometría de las BR coincidentes: la BR-040 y la BR-135 aparecen superpuestas a lo largo de 23,5 km. Si eso entra al modelo sin tratamiento, el mismo tramo de calzada se cuenta dos veces. La recolección, la reproyección y la limpieza de topología consumen la primera parte de cualquier proyecto de red, antes de calcular la primera ruta.

GisBR, un complemento para QGIS que desarrollo, se encarga de esa etapa. Las secciones siguientes muestran qué entrega en lugar de cada paso manual.

## Un municipio, un panel, un GeoPackage

GisBR funciona solo con PyQGIS y la biblioteca estándar de Python, sin `pip install`. El flujo comienza en el panel de diagnóstico: elijo la UF (estado), elijo el municipio (o un recorte regional), marco las fuentes que quiero y hago clic en **Carregar selecionadas** (cargar seleccionadas). Todo sale en SIRGAS 2000 (EPSG:4674), guardado en un GeoPackage.

Las fuentes están organizadas en nueve ejes temáticos. La red de transporte está en el eje **1. Transportes**, que es el tema de este post; los demás ejes siguen el mismo flujo y no requieren descarga aparte. También existe el modo región metropolitana, con las 84 RM del catálogo del IBGE (el instituto nacional de estadística de Brasil), para cuando el estudio cubre más de un municipio.

Lo que importa es lo que deja de existir: la lista de portales por visitar, los formatos por convertir y el proyecto QGIS armado capa por capa.

## La malla de OSM con su topología real

La red de OSM llega con los ways divididos en arcos en los `node_id` compartidos, es decir, la topología que el propio OSM ya registra. Las capas `osm_links` y `osm_nodes` traen `arc_id`, `from_node` y `to_node`, componente conexa y grado del nodo. Para modelado, incluyen `maxspeed`, `velocidade_kmh` y `comprimento_m`. Es lo que un grafo requiere, sin etapa intermedia de construcción.

La red puede ser vehicular o peatonal, y la carga corre en segundo plano, con barra de progreso y botón Cancelar. Para una región metropolitana, la red de OSM viene de una base preconstruida, con verificación de sha256 y caché local.

El [post de julio sobre la malla OSM](/es/2026/07/06/gisbr-0-3-2-osm-fim-experimental.html) presentó la primera versión de esta capa. La topología se rehízo desde entonces, y la [guía de la malla OSM](https://gisbr.dcamargo.com.br/guias/vias/) describe los campos en detalle.

## Carreteras y ferrocarriles oficiales como red enrutable

La malla interurbana suele ser la que da más trabajo. Desde la versión 1.2.0, seis fuentes oficiales se convierten en red enrutable, cada una con links, nodos, problemas y removidos:

- DNIT/SNV
- DER-MG
- DER-PR
- Siga-GO (malla vial del estado de Goiás)
- Ministerio de Infraestructura (ferrocarriles)
- IBGE BC250 (ferrocarriles)

Las carreteras del BC250 quedan fuera, porque esa capa mezcla jurisdicciones.

Al construir la red, GisBR aplica correcciones automáticas: los extremos a hasta 1 m se unifican, una unión en T a hasta 10 m divide la línea de destino y conecta el extremo allí, y los arcos coincidentes se colapsan. Es el caso de las BR repetidas de Contagem. Cada corrección queda registrada con `severidade=corrigido`, así que nada cambia en silencio.

Lo que no existe sale de la red. Un tramo planificado (`PLA`, o ferrocarril Planificado, En Estudio, En Obra) va a la capa de removidos, lo que elimina de una vez los 414 tramos del DNIT que en MG darían una ruta falsa. La carretera federal que el DER repite también sale cuando se marca el DNIT junto: en el recorte de Contagem, 22 de los 44 tramos del DER-MG eran federales.

Un límite: las mallas oficiales no traen sentido de tránsito, así que la red resultante es bidireccional.

## Una lista de lo que tiene mal la red

Una red generada a partir de datos reales tiene defectos, y lo que importa es encontrarlos antes de correr el modelo, no en el resultado de la asignación. Por eso GisBR guarda, junto con las capas de links y nodos, una capa de problemas (`osm_problemas` en la red de OSM) con tipo y severidad, para filtrar y revisar en el mapa.

Algunos tipos: `ilha`, un conjunto de arcos desconectado del resto, al que ninguna ruta llega; `mao_unica_sem_saida`, donde el sentido único atrapa el flujo; `ponta_quase_conectada`, dos extremos que casi se tocan y probablemente deberían; y `cruzamento_sem_no`, líneas que se cruzan sin nodo, lo que puede ser un error o un paso a desnivel. En las mallas oficiales, este último solo se señala, nunca se altera.

El extremo suelto, es decir, el callejón sin salida común, no se lista, porque es una situación normal de la malla vial.

## De la red al enrutamiento y a la asignación de tráfico

Con la red lista, lo que viene después depende del estudio. Desire Lines, otro complemento mío, tiene una pestaña de **Alocação em rodovias** (asignación en carreteras) que trabaja sobre la malla DNIT/SNV más DER obtenida con GisBR, que es una dependencia declarada. La capacidad por sentido sigue el HCM 6.ª edición, la asignación puede ser todo o nada o de equilibrio (MSA, método de promedios sucesivos, con función BPR), y el nivel de servicio sale de la relación v/c. El foco son las carreteras, no las vías urbanas; más detalles en la [página del proyecto](/es/portfolio/desire-lines.html).

[Logis](/es/2026/08/26/logis-plugin-qgis-coleta-residuos.html) usa la malla municipal descargada por GisBR en el panel Rede Viária (red vial) para planificar rutas de recolección de residuos (TSP y CVRP).

Quien prefiera scripts puede llamar la red de OSM directamente desde Processing, con el algoritmo `gisbr:osm_network`, que devuelve `LINKS`, `NODES` y `PROBLEMAS`:

```python
processing.run("gisbr:osm_network", {
    "CODE": "3118601",   # código IBGE do município
    "REDE": 0,           # 0 = veicular
    "LINKS": "TEMPORARY_OUTPUT",
    "NODES": "TEMPORARY_OUTPUT",
    "PROBLEMAS": "TEMPORARY_OUTPUT",
})
```

Para la demanda, GisBR carga los POI de OSM (`osm_pois`) con el predicado de osm2gmns, y el algoritmo `gisbr:export_poi_gmns` escribe un `poi.csv` con el formato de osm2gmns y grid2demand.

## Cómo empezar

GisBR está en el [repositorio oficial de complementos de QGIS](https://plugins.qgis.org/plugins/gisbr/). El paso a paso está en la página de [instalación](https://gisbr.dcamargo.com.br/instalacao/), y el código está en [GitHub](https://github.com/d-camargo/gisbr).

Después de instalar, abre el panel, elige un municipio y marca las fuentes del eje Transportes. La [guía de redes de transporte](https://gisbr.dcamargo.com.br/guias/redes-transporte/) y la [documentación](https://gisbr.dcamargo.com.br/) explican cada capa (las guías están en portugués). Para probar, carga la red de tu municipio y abre la capa de problemas antes que cualquier otra cosa.
