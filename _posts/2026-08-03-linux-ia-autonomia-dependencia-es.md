---
layout: post
title: "Dos años de Linux con IA: ¿emancipación o cambio de dependencia?"
lang: es
ref: linux-ia-autonomia-dependencia
category: "General"
permalink: /es/2026/08/03/linux-ia-autonomia-dependencia.html
image: /assets/images/posts/linux-ia-autonomia-dependencia.webp
---

La semana pasada la laptop dejó de volver del suspend. Pantalla negra, ventilador encendido, y solo un `Ctrl+Alt+F3` devolvía una terminal. Pegué la salida de `journalctl -b -1 -p err` en una conversación con la IA, recibí dos hipótesis en orden de probabilidad, probé la primera y en veinte minutos estaba de vuelta al trabajo. En 2020, ese mismo error habría consumido una noche de foro y probablemente habría terminado en una reinstalación.

![Laberinto isométrico atravesado por un hilo dorado que sigue hacia fuera del encuadre](/assets/images/posts/linux-ia-autonomia-dependencia.webp)

La ganancia es real y la uso todos los días. Lo que no sé decir es qué es exactamente: ¿la IA me dio la autonomía que yo no tenía por mi cuenta, o solo cambió la dependencia de lugar, a uno más cómodo?

## Dos intentos de Linux, con años de por medio

Ya había intentado migrar antes, más de una vez. El patrón era siempre el mismo: instalaba, lo usaba bien durante dos semanas, y entonces aparecía un problema cualquiera (tarjeta de red, controlador de video, impresora) y caía en una búsqueda que devolvía hilos de foro de 2014, una respuesta marcada como solución que no funcionaba en mi versión y un comentario que decía "resuelto, gracias" sin explicar qué se hizo. Después de unas horas así, volvía al sistema anterior.

Hoy hace más de dos años que no vuelvo. El escritorio corre Pop!\_OS y la laptop corre Ubuntu, y ninguno de los dos es un proyecto de fin de semana: es donde el trabajo ocurre. La diferencia entre esas dos fases es lo que este post persigue.

## Lo que cambió no fue el sistema

Linux mejoró en estos años, pero no al punto de explicar el cambio por sí solo. Las tarjetas de video propietarias todavía dan trabajo, las actualizaciones de kernel todavía rompen cosas. Lo que se acortó de verdad fue el ciclo de diagnóstico. Antes tenía que traducir mi error a los términos de alguien que había pasado por algo parecido, y esperar que la búsqueda acercara las dos cosas. Ahora entrego el mensaje de error exacto, con mi distribución y mi versión, y recibo una hipótesis que puedo probar enseguida. ¿Falló? Pego el nuevo error y sigo. La curva de aprendizaje se volvió más rápida porque cada intento se volvió más barato.

Esto viene con una salvedad que no se puede omitir: la IA también devuelve un comando equivocado con la misma seguridad con que devuelve el correcto. Ya recibí una opción que no existe en la versión instalada y una sugerencia de tocar una partición que yo no iba a ejecutar sin revisar. La verificación sigue siendo mía, y quien no verifica cambia una noche de foro por un `rm` mal explicado.

## Linux empuja hacia el software libre

Hay un efecto colateral de Linux que tardé en valorar. Cuando el sistema es libre, la solución que aparece primero también suele serlo: en lugar de comprar la licencia, buscas el paquete, el script, el complemento. Es el mismo terreno de donde sale buena parte de lo que publico aquí, QGIS y Python: quien ya leyó documentación de complementos para resolver un problema de proyección no se extraña de leer el `man` de una utilidad del sistema.

## ¿Emancipación o cambio de dependencia?

La lectura optimista tiene un argumento fuerte. Hoy elijo el sistema operativo por lo que hace por mí, y no por el tamaño del perjuicio si algo se rompe. Esa elección antes no estaba disponible: el miedo a quedar atrapado en un error me mantenía donde estaba. Ganar acceso a una decisión que antes era prohibitiva se parece bastante a la autonomía.

La lectura desconfiada tiene un argumento igualmente fuerte. StackOverflow salió de escena y la IA entró en su lugar, y la segunda es más cómoda, lo que la hace más difícil de ver como dependencia. Hay una diferencia concreta entre las dos. La respuesta del foro venía pegada al problema de otra persona: el contexto era distinto del mío, la versión era otra, y yo estaba obligado a entender lo suficiente para adaptarla. Ese trabajo de traducción era aburrido y era exactamente donde yo aprendía. La respuesta de la IA llega lista para mi caso exacto, lo que elimina la fricción y, junto con ella, elimina la obligación de entender.

No tengo un veredicto. Las dos lecturas describen bien lo que me pasa.

## El criterio que uso

Sin veredicto, queda una prueba práctica, que aplico después de resolver el problema: ¿quedó algo reutilizable o solo un comando pegado? Si mañana sé rehacerlo por mi cuenta, o al menos sé dónde buscar, fue aprendizaje. Si no sé ni decir qué hizo el comando, fue solo el problema quitándose del camino.

En la práctica esto se vuelve dos hábitos pequeños. Pedir el porqué junto con el comando, porque la explicación es la parte que queda. Y revisar lo que hace el comando antes de ejecutarlo, porque la verificación es lo que separa usar de obedecer.

## El mismo dilema en el aula

En el CEFET-MG la pregunta llega en otro formato, con código y trabajos entregados, y ahí pesa más. Veo una diferencia que importa entre dos usos: quien ya entiende el tema usa la IA para ir más rápido en lo que ya sabe hacer, y quien todavía no lo entiende la usa para saltarse justamente la parte que enseña. El comando funciona en ambos casos y el trabajo entregado es parecido. Lo que cambia es lo que queda después.

Sigo sin una respuesta cerrada, para mí y para ellos. Por ahora lo que tengo es el criterio: mirar lo que quedó después de resolver el problema.
