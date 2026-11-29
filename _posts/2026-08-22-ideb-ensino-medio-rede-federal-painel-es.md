---
layout: post
title: "Cómo calcular el Ideb de la red federal cuando el INEP no publica esa serie"
lang: es
ref: ideb-ensino-medio-rede-federal-painel
permalink: /es/2026/08/22/ideb-ensino-medio-rede-federal-painel.html
category: "General"
image: /assets/images/posts/ideb-ensino-medio-rede-federal-painel.webp
math: true
---

Entre 2019 y 2025 el promedio del Ideb de la educación media subió en las escuelas estaduales y cayó en las escuelas federales que calculé con un panel balanceado (explico el método más adelante): de 4,17 a 4,53 en la red estadual, de 5,63 a 5,42 en la federal. Los dos movimientos tienen la misma causa, y esa causa no es la nota del Saeb.

![Dos curvas diagramáticas lado a lado, una subiendo y otra cayendo, movidas por el mismo mecanismo dorado de trinquete entre ellas](/assets/images/posts/ideb-ensino-medio-rede-federal-painel.webp)

## Qué es el Ideb, en realidad

El Ideb es un producto: $$\text{Ideb} = P \times N$$. $$N$$ es la nota estandarizada del Saeb en Portugués y Matemática. $$P$$ es el indicador de rendimiento, que el INEP deriva de las tasas de aprobación registradas en el Censo Escolar. La planilla de divulgación del INEP trae $$P$$ y la tasa de aprobación bruta en columnas distintas, `VL_INDICADOR_REND` y `VL_APROVACAO`, y ellas divergen: en la red estadual de Minas Gerais en 2021, $$P$$ = 0,8769 frente a una aprobación bruta de 91,3%. Lo que entra en la identidad del índice es $$P$$, no la aprobación bruta que sale directo del Censo. Es una diferencia pequeña en la mayoría de los años, pero es real, y confundir las dos columnas es la primera forma de equivocarse en esta cuenta.

## El problema: el INEP no publica ese número

Quien quiere el Ideb de la educación media de una red estadual por UF encuentra el número listo en la pestaña "UF e Regiões (EM)" de la planilla de divulgación. Quien quiere el mismo número para la red federal no lo encuentra: esa pestaña solo trae Total, Privada y Estadual. La red federal simplemente no tiene fila allí. En las dos planillas de divulgación que uso aquí, la forma de llegar a un Ideb de la red federal es calcularlo escuela por escuela, en la pestaña de divulgación por escuela. No verifiqué si alguna otra planilla del INEP, fuera de esas dos, trae la red federal ya agregada.

## La trampa del promedio directo

Esto parece resuelto con un promedio simple de las escuelas federales que el INEP publicó ese año. No lo está. Cobertura de escuelas federales con Ideb divulgado, en Brasil: 135 en 2017, 151 en 2019, 35 en 2021, 157 en 2023, 236 en 2025. En Minas Gerais: 21, 18, 4, 21, 37. Una escuela solo tiene Ideb publicado cuando alcanza el mínimo de participantes en el Saeb y el mínimo de conclusión del ciclo, y ese conjunto de escuelas cambia de composición en cada edición. La caída a 35 escuelas en 2021, en todo Brasil, es la pandemia derribando la participación, no la red federal encogiéndose.

Un promedio que mezcla conjuntos distintos de escuelas cada año no mide la evolución de la red: mide la composición de quienes divulgaron ese año. Es la misma razón por la cual en este cálculo ya está prohibido publicar el promedio anual agregado de las unidades del CEFET-MG (ninguna de las 9 tiene serie completa en las 5 ediciones, y la composición de quienes divulgan cambia año a año). El problema es el mismo, solo que a escala nacional.

## El método: panel balanceado y descomposición de Shapley

La salida es restringir la comparación a las escuelas que tienen dato divulgado en los dos años comparados, un panel balanceado. Eso descarta la mayor parte de las 596 escuelas federales listadas en la planilla de 2025 (quedan 70 en el recorte 2019 a 2025, en Brasil), pero garantiza que la variación medida viene de la misma escuela en los dos puntos, no de la entrada y salida de escuelas en la muestra.

Con el panel cerrado, descompongo la variación del índice entre los dos factores de la identidad usando la descomposición de Shapley del producto, que reparte la variación de $$P \times N$$ en dos parcelas que suman exactamente la variación observada:

$$\text{efecto flujo} = (P_1 - P_0) \times \frac{N_0 + N_1}{2}$$

$$\text{efecto aprendizaje} = (N_1 - N_0) \times \frac{P_0 + P_1}{2}$$

La primera aísla cuánto del producto cambió porque cambió el indicador de rendimiento, con la nota fijada en el promedio de los dos años; la segunda aísla cuánto cambió porque cambió la nota, con el indicador fijado en el promedio. Las dos sumadas cierran con la variación del producto $$P \times N$$, sin residuo.

## Probando el método antes de usarlo

Antes de aplicar este panel a un dato que el INEP no publica, lo probé contra un dato que el INEP sí publica: la serie oficial estadual de Minas Gerais, calculada por el propio INEP sobre toda la red, y ya descompuesta anteriormente en este cálculo. Si el panel balanceado reproduce la descomposición oficial dentro de un margen pequeño, el método no está distorsionando la lectura al restringir la muestra.

En el intervalo 2017 a 2025, el panel estadual de Minas devuelve 79,2% de efecto flujo, frente a 80,6% en la serie oficial del INEP. En el intervalo 2019 a 2025, devuelve 104,5%, frente a 106,4% oficial. La diferencia queda por debajo de 2 puntos porcentuales en los dos casos. Así se valida un método antes de usarlo en un recorte que no tiene contraparte oficial para comparar.

## El resultado: Brasil, 2019 a 2025

Con el método validado, aplico el mismo panel al recorte que motivó el cálculo: el Ideb de la educación media de la red federal en Brasil, que el INEP no publica como serie.

| Red (panel) | Año | Ideb promedio | P (indicador) | Aprobación bruta | Nota Saeb (N) |
|---|---|---|---|---|---|
| Federal (70 escuelas) | 2019 | 5,63 | 0,9203 | 91,77% | 6,10 |
| Federal (70 escuelas) | 2025 | 5,42 | 0,9362 | 93,47% | 5,79 |
| Estadual (10.713 escuelas) | 2019 | 4,17 | 0,8930 | 89,12% | 4,65 |
| Estadual (10.713 escuelas) | 2025 | 4,53 | 0,9622 | 96,12% | 4,70 |

La columna Ideb promedio es el promedio del Ideb publicado escuela por escuela. La descomposición de abajo opera sobre el producto de los promedios de $$P$$ y $$N$$, que va de 5,618 a 5,416 en la red federal y de 4,156 a 4,520 en la estadual: es contra esa variación que las dos parcelas cierran sin residuo, y de ahí la diferencia de centésimas respecto de la columna de Ideb promedio.

Y la descomposición de Shapley del producto $$P \times N$$ en cada red:

| Red | Efecto flujo | % del total | Efecto aprendizaje | % del total |
|---|---|---|---|---|
| Federal | +0,0943 | -46,8% | -0,2959 | 146,8% |
| Estadual | +0,3238 | 88,8% | +0,0407 | 11,2% |

La lectura es la misma en las dos redes, y es el punto central de este post: donde el indicador de rendimiento todavía tenía margen para subir, el índice subió con la nota del Saeb prácticamente quieta (en la estadual, casi 90% de la ganancia viene del flujo). Donde ya estaba cerca del techo, como en la red federal, el margen se acabó, y la caída de la nota apareció casi entera en el índice: el efecto aprendizaje negativo (-0,2959) es mayor en módulo que la propia caída del producto (-0,2017), porque el flujo todavía tiró un poco hacia arriba, sin compensar la caída de la nota.

## Las salvedades, sin suavizar

Este número no es el Ideb oficial de la red federal, por cinco motivos concretos:

**No está ponderado por alumno.** Lo que el panel calcula es el promedio simple del Ideb entre escuelas. El Ideb oficial que el INEP publica para una red sale del conjunto de los alumnos de la red, no del promedio de las escuelas. Son cuentas distintas, y el promedio simple puede alejarse cuando escuelas grandes y pequeñas se comportan de forma diferente.

**Sesgo de selección.** El panel usa 70 de las 596 escuelas federales listadas en la planilla de 2025. Son las escuelas que lograron mantener la divulgación en los dos años comparados, lo que ya es, en sí, una característica no aleatoria.

**El panel federal de Minas Gerais no entra en esta comparación.** Tiene 10 escuelas en el recorte 2019 a 2025, por debajo de lo que se puede tratar como representativo, y por eso quedó fuera.

**Composición del panel federal nacional.** De las 70 escuelas, 63 son institutos federales, CEFET o escuelas técnicas vinculadas a universidades; 5 son colegios de aplicación o afines; 2 son colegios militares. Excluir los dos colegios militares del cálculo no cambia el resultado.

**2021 queda fuera de cualquier comparación.** La pandemia infló artificialmente el indicador de flujo en prácticamente todas las redes, con aprobación automática y participación reducida en el Saeb, lo que vuelve poco confiable cualquier lectura que incluya 2021 como punto de comparación.

## Qué queda

El índice mide dos cosas, y solo una de ellas es aprendizaje. Es posible subir el Ideb sin subir el aprendizaje, y la red estadual hizo exactamente eso entre 2019 y 2025. También es posible que la nota caiga y el índice caiga junto, incluso con la aprobación subiendo, porque el margen del flujo ya se había acabado: fue lo que ocurrió en la red federal. Las dos cosas son el mismo mecanismo visto desde dos puntos de partida distintos, y ninguna de las dos aparece si la lectura se detiene en el número publicado sin abrir el producto.

---

*Fuente: INEP, planilla de divulgación del Ideb por escuela de la educación media, edición 2025 (`divulgacao_ensino_medio_escolas_2025.xlsx`, pestaña "IDEB_Escolas (ENSINO MÉDIO)"). El archivo bruto tiene sha256 registrado y el cálculo, incluyendo el panel balanceado y la descomposición de Shapley, es reproducible a partir de él.*
