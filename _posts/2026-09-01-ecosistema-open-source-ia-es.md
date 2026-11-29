---
layout: post
title: "Nadie tiene tiempo de aprender un software más: la IA y el código abierto"
lang: es
ref: ecossistema-open-source-ia
permalink: /es/2026/09/01/ecosistema-open-source-ia.html
category: "General"
image: /assets/images/posts/ecossistema-open-source-ia.webp
---

El mes pasado necesitaba una malla de vuelo fotogramétrico sobre un área que ya estaba abierta en QGIS, con el límite del terreno y el relieve al lado. Había tres salidas: aprender QGroundControl y redibujar el polígono allí dentro, sobre una imagen de satélite sin ninguna de esas capas; calcular los transectos a mano, en una hoja de cálculo; o leer el código de QGroundControl y traer ese cálculo a QGIS.

![Pared isométrica de cajas oscuras cerradas con una única caja abierta e iluminada en dorado](/assets/images/posts/ecossistema-open-source-ia.webp)

Elegí la tercera, que costó semanas en lugar de las dos tardes de las otras, y aun así valió la pena. La pregunta que quedó: ¿cuándo vale más agregar la función al software que ya está abierto que aprender uno más?

## La cuenta que no cierra

El catálogo de herramientas abiertas crece cada mes: un plugin nuevo en el repositorio de QGIS, una biblioteca nueva de datos geoespaciales en Python, una aplicación nueva para validar o convertir algo. Casi todo gratis, y mucho resolviendo problemas reales.

Lo que no crece es el tiempo. Cada herramienta nueva cobra una curva de aprendizaje antes de devolver algo: instalar, entender el modelo de datos, descubrir dónde la salida no encaja con el resto del flujo. Esa curva se paga en horas de trabajo, tomadas del mismo lugar de donde sale el plazo. El cuello de botella del ecosistema abierto hoy no está en la oferta de herramientas, sino en la atención disponible para repartir entre las que ya existen.

## Aprender la herramienta o pedir el resultado

Sequoia publicó en [Services: The New Software](https://sequoiacap.com/article/services-the-new-software) un argumento que sirve para leer este impasse desde abajo. Separa copiloto de piloto automático: el copiloto vende la herramienta al profesional, que sigue respondiendo por el resultado; el piloto automático vende el resultado directamente a quien lo necesita. La apuesta se sostiene en el presupuesto: el gasto en servicios es del orden de seis veces el gasto en la herramienta equivalente.

> "If you sell the tool, you're in a race against the model. But if you sell the work, every improvement makes your service faster, cheaper, and harder to compete with."

El artículo mira a quien vende; del lado de quien usa, la misma frase describe otra cosa. El ingeniero que debe entregar la sectorización de la recolección el viernes no quiere el software de ruteo, quiere los sectores. Pero la herramienta no desaparece cuando sale de la vista: sigue funcionando en algún lugar, y alguien sigue respondiendo por lo que produjo.

## Por qué el código abierto acorta el camino

Personalizar software cerrado tiene un único camino: abrir un ticket y esperar el roadmap del proveedor, que no va a priorizar lo que interesa a pocos clientes.

Con código abierto se puede leer, cambiar y ejecutar el mismo día. Lo que siempre encareció esta ruta fue entender la base de código ajena antes de tocar una sola línea, y ese es el precio que bajó: le entrego el repositorio a la IA, pregunto dónde vive el cálculo que me interesa, y la lectura que llevaría días lleva una tarde.

QGC4QGIS depende de eso dos veces. Reimplementa en QGIS el generador de mallas de QGroundControl, la clase `SurveyComplexItem`: un proyecto abierto para leer el algoritmo, otro para recibir el resultado. Con el código en la mano, cambiar el software se volvió rápido; dónde se entrega el cambio es otra cuestión.

## Hacer crecer lo que ya está instalado

Una funcionalidad nueva puede entregarse como un sitio o aplicación más, que el usuario instala y pasa a cargar, o como extensión del software que ya tiene abierto. La segunda cobra cero curva de aprendizaje nueva.

**El dato ya está ahí.** El plugin trabaja sobre las capas del proyecto abierto, en el sistema de coordenadas ya definido, con la simbología ya ajustada. Una aplicación nueva obliga a exportar, convertir y reimportar, y ese ir y venir suele costar más de lo que la funcionalidad ahorra. En la [edición de horarios de SIG-Bus](/es/2026/08/15/sig-bus-edicao-gtfs-ajustar-horarios.html), el feed GTFS ya está en QGIS cuando el planificador decide retrasar los viajes de la mañana.

**La plataforma ya resolvió el resto.** Quien escribe dentro de QGIS hereda lectura de formatos, reproyección, edición, impresión y la caja de herramientas de procesamiento sin escribir una línea de eso. Fuera de él, ese resto se convierte en el proyecto entero.

**La ganancia se acumula en el mismo lugar.** Treinta funcionalidades repartidas en treinta aplicaciones se disputan la misma atención escasa; las mismas treinta dentro de QGIS llegan a quien ya abrió el programa esta mañana.

El límite es claro, y ignorarlo lo convierte en regla universal: vale mientras quien vaya a usar el resultado ya esté dentro de la plataforma. Para un gestor que nunca abrió QGIS, empaquetar el análisis como plugin no entrega nada, y ahí la página o el panel es la elección correcta.

## El costo que aparece después

Escribir la personalización se abarató. Mantenerla, no. Cada una es un fork o un plugin que alguien carga en el tiempo: QGIS avanza de la serie 3.34 a la 4.x, Qt5 pasa a Qt6, NumPy 2.x rompe una importación de GDAL que funcionaba desde hacía años. La IA acelera la escritura, no el mantenimiento, porque mantener consiste en seguir a cuatro proyectos que no acordaron nada entre sí.

Es la diferencia entre el script de una tarde y el complemento que sigue instalándose dentro de dos años. Con [Logis](/es/2026/08/26/logis-plugin-qgis-coleta-residuos.html), entrar en el repositorio oficial fue el comienzo del trabajo: cada versión nueva de QGIS es una oportunidad de que algo se rompa en una máquina que no tengo cómo probar.

## Quién verifica el resultado

Si la salida es pedir el resultado en lugar de aprender la herramienta, queda una pregunta: ¿quién se da cuenta cuando el resultado salió mal?

La propia fuente da el vocabulario, al separar ejecución de juicio. La IA ya ejecuta bien lo que tiene reglas definidas; la decisión que depende de experiencia y de responsabilidad todavía no. En transporte el error no se queda en la pantalla: una sectorización que el camión no cumple se convierte en horas extra y calles sin servicio, y quien firma eso es el profesional.

Ya escribí aquí sobre [Linux con IA](/es/2026/08/03/linux-ia-autonomia-dependencia.html), y allí la duda era personal, sobre qué queda después de que el problema se resuelve. Aquí es profesional, porque quien paga el error no es quien lo cometió.

## Lo que hago en la práctica

La pregunta que me hago antes de empezar es siempre la misma: ¿quiero la herramienta o quiero el resultado?

Si el resultado es de una sola vez, script desechable, y no invierto un minuto en dejarlo presentable. Si se vuelve rutina, se vuelve plugin de la herramienta que ya está abierta, y no algo nuevo para instalar. Ahí entra la segunda prueba, la más honesta: ¿podría mantener esto sin la IA al lado? Cuando la respuesta es no, lo que tengo es una deuda con plazo indefinido.

Y, si se vuelve plugin, lo publico en el repositorio oficial en lugar de guardar el fork en casa. Publicado, aparece el costo de mantenimiento: el usuario abre un issue, una versión nueva rompe algo. Guardado, sigue existiendo, pero invisible, y el beneficio queda parado conmigo.
