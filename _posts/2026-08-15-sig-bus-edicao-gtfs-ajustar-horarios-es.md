---
layout: post
title: "SIG-Bus: editar los horarios de una línea de GTFS sin abrir el .zip"
lang: es
ref: sig-bus-edicao-gtfs-ajustar-horarios
category: "Ingeniería de Transporte"
permalink: /es/2026/08/15/sig-bus-edicao-gtfs-ajustar-horarios.html
image: /assets/images/posts/sig-bus-edicao-gtfs.webp
---

El feed de BHTrans está cargado en QGIS, la línea 3350 está seleccionada y algunos viajes de la mañana deben salir diez minutos más tarde. Por el camino manual, eso significa descomprimir el `.zip`, abrir un `stop_times.txt` con cientos de miles de registros, encontrar las filas correctas entre los viajes de toda la ciudad, corregir horario por horario sin romper la referencia a `trip_id` y `stop_id`, y volver a comprimir con la esperanza de que el resultado siga siendo un feed válido.

![grilla de horarios de una línea de autobús, con un viaje desplazado resaltado](/assets/images/posts/sig-bus-edicao-gtfs.webp)

Planificar la operación sobre un estándar internacional es lo que permite usar herramientas que nadie escribió para esa ciudad: el mismo feed se abre en QGIS, en un validador público o en la aplicación del pasajero. El precio del estándar es su estructura, un conjunto de tablas amarradas por claves foráneas, y un horario editado a mano en un archivo de texto no avisa cuando esa amarra se pierde. La pestaña **Edición GTFS** de SIG-Bus existe para esa parte del trabajo.

## Una copia de trabajo, no el feed original

Antes de tocar cualquier campo, el problema es la seguridad del dato. **Entrar en modo edición** clona el GeoPackage de análisis (`feed.gpkg`) en una copia de trabajo aislada, el `feed_edit.gpkg`. Todo lo que viene después ocurre en esa copia, y el feed de análisis nunca se modifica directamente.

Eso cambia el costo de equivocarse. Si ya hay una edición en curso, el complemento pregunta si quieres **Retomar** desde donde la dejaste o **Recomenzar** desde un borrador limpio, y **Descartar edición** elimina el borrador, devolviendo la pestaña a su estado inicial. El borrador queda guardado hasta que lo exportes o lo descartes.

## Por qué `stop_times` solo se abre filtrada

El cuello de botella de editar GTFS en un SIG es el tamaño de una sola tabla. En el feed de Belo Horizonte el `stop_times.txt` pesa 136 MB, y en feeds grandes la tabla llega a millones de registros: cargada completa, bloquea QGIS. Por eso los campos **Línea (route_short_name)** y **Viaje (trip_id)** se activan cuando `stop_times` es la tabla elegida, y su llenado es obligatorio. Solo los horarios de ese viaje entran en la sesión de edición.

![pestaña Edición GTFS de SIG-Bus, con la tabla stop_times seleccionada y los filtros de línea 3350 y de viaje completados](/assets/images/posts/sigbus02/1.webp)

El motor de edición es híbrido, y a propósito: el complemento se encarga del ciclo (entrar, filtrar, validar, exportar, descartar) y quien edita es la tabla de atributos de QGIS, con deshacer, rehacer y calculadora de campos. Los campos de ID y de clave foránea se abren como solo lectura, para que la integridad no se rompa por un clic distraído.

## La línea completa en una matriz

Filtrar por viaje resuelve el rendimiento y crea otro límite: la tabla de atributos muestra un viaje a la vez, y quien decide un horario está mirando el intervalo entre salidas, no una columna aislada.

El botón **Ajustar horarios** abre la línea completa, con una pestaña por sentido (`direction_id` 0 para Ida, 1 para Vuelta). Las paradas quedan en las filas y los viajes en las columnas; cada columna lleva `V1`, `V2`, `V3` con la primera salida en `HH:MM` justo debajo, y el `trip_id` en el tooltip. Debajo de la matriz, separado por un divisor arrastrable, está el diagrama de bloques de la misma línea.

![ventana Ajustar Horarios de la línea 3350, con la matriz de paradas y viajes arriba y el diagrama de bloques abajo](/assets/images/posts/sigbus02/2.webp)

Dos detalles de lectura evitan confusión. Una celda con `-` es una parada que ese viaje no realiza: sigue editable, pero lo que se escriba allí se ignora al guardar, porque la ventana nunca crea una parada nueva en un viaje. Y el horario posterior a la medianoche se escribe pasando de las 24 h (`25:10:00`), como manda el estándar.

## Escribir un horario desplaza el viaje completo

Ajustar celda por celda sería cambiar un trabajo manual por otro. La decisión de diseño que cambia esto: escribir un horario en una celda desplaza el viaje completo, y los demás horarios lo acompañan preservando los tiempos de recorrido entre paradas. Retrasar la salida de V7 en diez minutos mueve todas las paradas siguientes de V7.

La selección está enlazada en los dos paneles: hacer clic en una barra del diagrama coloca el cursor en la columna de ese viaje en la matriz, y hacer clic en una celda selecciona el viaje en el diagrama, así que el viaje que llamó la atención en el gráfico se encuentra en la tabla sin buscar columna por columna. Para el ajuste fino, con un viaje seleccionado en el diagrama, `>` y `<` desplazan solo la salida o solo la llegada y `+` y `-` desplazan el viaje completo, con el paso en minutos tomado del campo **Paso**.

## Aplicar al feed, validar, exportar

Hasta aquí nada tocó ningún archivo: el borrador vive en memoria. **Aplicar al feed** valida la grilla antes de guardar (un error bloquea, una advertencia pregunta) y guarda únicamente los viajes cuyos horarios cambiaron. Lo que queda intacto importa tanto como lo que cambia: solo se reescriben `arrival_time` y `departure_time`, y el trazado (`shape_id`), los `trip_id`, el `block_id` y el número de viajes permanecen como estaban.

Con la ventana cerrada, **Validar** comprueba la integridad referencial y el formato de hora, fecha y coordenada, detallando cada falla en el registro del complemento. **Exportar .zip** ejecuta el validador de nuevo, aborta si hay un error fatal, pregunta si hay solo una advertencia, y reconstruye las coordenadas de `stops.txt` y `shapes.txt` a partir de la geometría que está en el mapa. Sale un GTFS estándar, que vuelve a cualquier herramienta que lea el formato.

Vale registrar dónde encaja esto: el software de gestión de transporte público suele ser caro, cerrado y vendido por suscripción, y quien trabaja en una alcaldía pequeña termina sin ninguna herramienta. QGIS ya está en esos escritorios, y SIG-Bus es un complemento libre sobre él: esa es la brecha que el proyecto intenta cubrir. El [repositorio](https://github.com/d-camargo/sig-bus) está abierto para usar, reportar problemas o contribuir.
