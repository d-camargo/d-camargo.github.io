---
layout: post
title: "Comment calculer l'Ideb du réseau fédéral quand l'INEP ne publie pas cette série"
lang: fr
ref: ideb-ensino-medio-rede-federal-painel
permalink: /fr/2026/08/22/ideb-ensino-medio-rede-federal-painel.html
category: "Général"
image: /assets/images/posts/ideb-ensino-medio-rede-federal-painel.webp
math: true
---

Entre 2019 et 2025, la moyenne de l'Ideb du lycée (enseignement secondaire) a augmenté dans les établissements des États et baissé dans les établissements fédéraux que j'ai calculés sur un panel équilibré (j'explique la méthode plus loin) : de 4,17 à 4,53 dans le réseau des États, de 5,63 à 5,42 dans le réseau fédéral. Les deux mouvements ont la même cause, et cette cause n'est pas la note du Saeb.

![Deux courbes schématiques côte à côte, l'une montante et l'autre descendante, mues par le même mécanisme doré à cliquet placé entre elles](/assets/images/posts/ideb-ensino-medio-rede-federal-painel.webp)

## Ce qu'est vraiment l'Ideb

L'Ideb est un produit : $$\text{Ideb} = P \times N$$. $$N$$ est la note standardisée du Saeb en portugais et en mathématiques. $$P$$ est l'indicateur de rendement, que l'INEP déduit des taux de réussite enregistrés dans le Censo Escolar. Le tableur de diffusion de l'INEP présente $$P$$ et le taux de réussite brut dans des colonnes distinctes, `VL_INDICADOR_REND` et `VL_APROVACAO`, et elles divergent : dans le réseau des États du Minas Gerais en 2021, $$P$$ = 0,8769 contre un taux de réussite brut de 91,3 %. Ce qui entre dans l'identité de l'indice est $$P$$, et non le taux de réussite brut issu directement du Censo. L'écart est faible la plupart des années, mais il est réel, et confondre les deux colonnes est la première façon de se tromper dans ce calcul.

## Le problème : l'INEP ne publie pas ce chiffre

Qui veut l'Ideb du lycée d'un réseau d'État par UF trouve le chiffre tout prêt dans l'onglet « UF e Regiões (EM) » du tableur de diffusion. Qui veut le même chiffre pour le réseau fédéral ne le trouve pas : cet onglet ne contient que Total, Privé et État. Le réseau fédéral n'y a tout simplement pas de ligne. Dans les deux tableurs de diffusion que j'utilise ici, la façon d'obtenir un Ideb du réseau fédéral est de le calculer établissement par établissement, dans l'onglet de diffusion par établissement. Je n'ai pas vérifié si un autre tableur de l'INEP, en dehors de ces deux-là, présente le réseau fédéral déjà agrégé.

## Le piège de la moyenne directe

Cela semble réglé par une simple moyenne des établissements fédéraux que l'INEP a publiés cette année-là. Ce n'est pas le cas. Couverture des établissements fédéraux avec Ideb diffusé, au Brésil : 135 en 2017, 151 en 2019, 35 en 2021, 157 en 2023, 236 en 2025. Dans le Minas Gerais : 21, 18, 4, 21, 37. Un établissement n'a un Ideb publié que s'il atteint le minimum de participants au Saeb et le minimum d'achèvement du cycle, et cet ensemble d'établissements change de composition à chaque édition. La chute à 35 établissements en 2021, dans tout le Brésil, vient de la pandémie qui a fait chuter la participation, et non d'un rétrécissement du réseau fédéral.

Une moyenne qui mélange à chaque année un ensemble différent d'établissements ne mesure pas l'évolution du réseau : elle mesure la composition de ceux qui ont diffusé cette année-là. C'est la même raison pour laquelle, dans ce calcul, il est déjà interdit de publier la moyenne annuelle agrégée des unités du CEFET-MG (aucune des 9 n'a de série complète sur les 5 éditions, et la composition de ceux qui diffusent change d'une année à l'autre). Le problème est le même, à l'échelle nationale.

## La méthode : panel équilibré et décomposition de Shapley

La solution consiste à restreindre la comparaison aux établissements qui ont une donnée diffusée dans les deux années comparées, un panel équilibré. Cela écarte la plupart des 596 établissements fédéraux listés dans le tableur de 2025 (il en reste 70 dans le périmètre 2019 à 2025, au Brésil), mais garantit que la variation mesurée vient du même établissement aux deux dates, et non de l'entrée et de la sortie d'établissements de l'échantillon.

Le panel étant fixé, je décompose la variation de l'indice entre les deux facteurs de l'identité à l'aide de la décomposition de Shapley du produit, qui répartit la variation de $$P \times N$$ en deux parts dont la somme est exactement la variation observée :

$$\text{effet flux} = (P_1 - P_0) \times \frac{N_0 + N_1}{2}$$

$$\text{effet apprentissage} = (N_1 - N_0) \times \frac{P_0 + P_1}{2}$$

La première isole la part du produit qui a changé parce que l'indicateur de rendement a changé, la note étant fixée à la moyenne des deux années ; la seconde isole la part qui a changé parce que la note a changé, l'indicateur étant fixé à la moyenne. Les deux additionnées bouclent avec la variation du produit $$P \times N$$, sans résidu.

## Tester la méthode avant de l'utiliser

Avant d'appliquer ce panel à une donnée que l'INEP ne publie pas, je l'ai testé sur une donnée que l'INEP publie : la série officielle des États pour le Minas Gerais, calculée par l'INEP lui-même sur l'ensemble du réseau, et déjà décomposée plus tôt dans ce calcul. Si le panel équilibré reproduit la décomposition officielle avec une faible marge, la méthode ne déforme pas la lecture en restreignant l'échantillon.

Sur l'intervalle 2017 à 2025, le panel des États du Minas Gerais donne 79,2 % d'effet flux, contre 80,6 % dans la série officielle de l'INEP. Sur l'intervalle 2019 à 2025, il donne 104,5 %, contre 106,4 % en officiel. L'écart reste inférieur à 2 points de pourcentage dans les deux cas. C'est ainsi que l'on valide une méthode avant de l'employer sur un périmètre qui n'a pas de référence officielle pour la vérifier.

## Le résultat : Brésil, 2019 à 2025

La méthode validée, j'applique le même panel au périmètre qui a motivé ce calcul : l'Ideb du lycée du réseau fédéral au Brésil, que l'INEP ne publie pas sous forme de série.

| Réseau (panel) | Année | Ideb moyen | P (indicateur) | Réussite brute | Note Saeb (N) |
|---|---|---|---|---|---|
| Fédéral (70 établissements) | 2019 | 5,63 | 0,9203 | 91,77 % | 6,10 |
| Fédéral (70 établissements) | 2025 | 5,42 | 0,9362 | 93,47 % | 5,79 |
| États (10 713 établissements) | 2019 | 4,17 | 0,8930 | 89,12 % | 4,65 |
| États (10 713 établissements) | 2025 | 4,53 | 0,9622 | 96,12 % | 4,70 |

La colonne Ideb moyen est la moyenne de l'Ideb publié établissement par établissement. La décomposition ci-dessous opère sur le produit des moyennes de $$P$$ et de $$N$$, qui passe de 5,618 à 5,416 dans le réseau fédéral et de 4,156 à 4,520 dans le réseau des États : c'est avec cette variation que les deux parts bouclent sans résidu, d'où l'écart de quelques centièmes par rapport à la colonne Ideb moyen.

Et la décomposition de Shapley du produit $$P \times N$$ dans chaque réseau :

| Réseau | Effet flux | % du total | Effet apprentissage | % du total |
|---|---|---|---|---|
| Fédéral | +0,0943 | -46,8 % | -0,2959 | 146,8 % |
| États | +0,3238 | 88,8 % | +0,0407 | 11,2 % |

La lecture est la même dans les deux réseaux, et c'est le point central de cet article : là où l'indicateur de rendement avait encore de la marge pour monter, l'indice a augmenté alors que la note du Saeb était pratiquement stable (dans le réseau des États, près de 90 % du gain vient du flux). Là où il était déjà proche du plafond, comme dans le réseau fédéral, la marge s'est épuisée, et la baisse de la note est apparue presque entièrement dans l'indice : l'effet apprentissage négatif (-0,2959) est plus grand en valeur absolue que la baisse du produit lui-même (-0,2017), parce que le flux a encore tiré un peu vers le haut, sans compenser la baisse de la note.

## Les réserves, sans les atténuer

Ce chiffre n'est pas l'Ideb officiel du réseau fédéral, pour cinq raisons concrètes :

**Il n'est pas pondéré par élève.** Ce que le panel calcule est la moyenne simple de l'Ideb entre établissements. L'Ideb officiel que l'INEP publie pour un réseau provient de l'ensemble des élèves du réseau, et non de la moyenne des établissements. Ce sont des calculs différents, et la moyenne simple peut s'en écarter lorsque les grands et les petits établissements se comportent différemment.

**Biais de sélection.** Le panel utilise 70 des 596 établissements fédéraux listés dans le tableur de 2025. Ce sont les établissements qui ont réussi à maintenir leur diffusion dans les deux années comparées, ce qui est déjà, en soi, une caractéristique non aléatoire.

**Le panel fédéral du Minas Gerais n'entre pas dans cette comparaison.** Il compte 10 établissements dans le périmètre 2019 à 2025, en dessous de ce que l'on peut considérer comme représentatif, et il a donc été écarté.

**Composition du panel fédéral national.** Sur les 70 établissements, 63 sont des instituts fédéraux, des CEFET ou des écoles techniques rattachées à des universités ; 5 sont des collèges d'application ou assimilés ; 2 sont des collèges militaires. Exclure les deux collèges militaires du calcul ne change pas le résultat.

**2021 est exclu de toute comparaison.** La pandémie a gonflé artificiellement l'indicateur de flux dans pratiquement tous les réseaux, avec passage automatique et participation réduite au Saeb, ce qui rend peu fiable toute lecture incluant 2021 comme point de comparaison.

## Ce qu'il faut retenir

L'indice mesure deux choses, et une seule est de l'apprentissage. Il est possible de faire monter l'Ideb sans faire monter l'apprentissage, et le réseau des États l'a fait exactement entre 2019 et 2025. Il est aussi possible que la note baisse et que l'indice baisse avec elle, même quand le taux de réussite augmente, parce que la marge du flux était déjà épuisée : c'est ce qui s'est passé dans le réseau fédéral. Les deux cas relèvent du même mécanisme vu de deux points de départ différents, et aucun des deux n'apparaît si la lecture s'arrête au chiffre publié sans ouvrir le produit.

---

*Source : INEP, tableur de diffusion de l'Ideb par établissement du lycée, édition 2025 (`divulgacao_ensino_medio_escolas_2025.xlsx`, onglet « IDEB_Escolas (ENSINO MÉDIO) »). Le fichier brut a un sha256 enregistré et le calcul, y compris le panel équilibré et la décomposition de Shapley, est reproductible à partir de lui.*
