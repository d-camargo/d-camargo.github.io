---
layout: post
title: "Sioux Falls et Frank-Wolfe : l'affectation à l'équilibre dans Desire Lines"
lang: fr
ref: desire-lines-frank-wolfe-sioux-falls
category: "Ingénierie des transports"
image: /assets/images/posts/desire-lines-frank-wolfe-sioux-falls.webp
permalink: /fr/2026/10/30/desire-lines-frank-wolfe-sioux-falls.html
---

L'affectation à l'équilibre est le problème que résolvent les outils de planification des transports lorsqu'ils prennent en compte la congestion. L'article de LeBlanc, Morlok et Pierskalla, de 1975, a montré comment la calculer sur un réseau routier, et le réseau qu'il utilise, Sioux Falls, est devenu le test sur lequel se mesurent les implémentations. La version 0.7.1 de **Desire Lines** affecte désormais à l'équilibre avec l'algorithme de Frank-Wolfe, et j'ai validé le résultat sur ce même réseau.

![Réseau de Sioux Falls dessiné avec des lignes de flux d'épaisseur variable sur fond sombre](/assets/images/posts/desire-lines-frank-wolfe-sioux-falls.webp)

## Pourquoi l'article de 1975 compte

L'histoire jusqu'à lui tient en quatre étapes :

- **1952 :** Wardrop énonce le principe d'équilibre de l'usager : aucun conducteur ne réduit son temps de trajet en changeant d'itinéraire seul.
- **1956 :** Beckmann, McGuire et Winsten montrent que cet équilibre est la solution d'un problème d'optimisation convexe. Ortúzar et Willumsen (2011) résument la suite : le principe date de 1952, la formulation mathématique est venue quatre ans plus tard, et "it took several more years" avant l'apparition d'algorithmes adaptés à la pratique.
- **1956 :** Frank et Wolfe publient un algorithme de programmation non linéaire.
- **1975 :** LeBlanc, Morlok et Pierskalla (*Transportation Research* 9, 309-318) appliquent Frank-Wolfe à la formulation de Beckmann et montrent que l'équilibre sur un réseau routier est calculable. Le cas test est Sioux Falls.

Depuis, le réseau est resté. Il fait partie de la collection publique **Transportation Network Test Problems** (TNTP, de Hillel Bar-Gera), maintenue dans le dépôt [bstabler/TransportationNetworks](https://github.com/bstabler/TransportationNetworks/tree/master/SiouxFalls). Le README de la collection indique que le réseau "was used in many publications" et qu'il sert à déboguer du code ("good for code debugging"). C'est l'usage que j'en fais ici.

## Le problème et le réseau

Avec la congestion, le temps de trajet dépend du flux sur le lien, et le flux dépend du temps, parce que les conducteurs choisissent leur itinéraire d'après le temps. Le **tout-ou-rien** (AoN, *all-or-nothing*) ignore cette boucle : il charge toute la demande sur le plus court chemin en flux libre. Il sert de diagnostic des endroits où la capacité manquerait, mais ce n'est pas un équilibre.

**Frank-Wolfe** (FW) résout la boucle par itérations. À chaque itération, il charge en tout-ou-rien avec les temps actuels, ce qui donne une direction, et décide de la distance à parcourir dans cette direction par une **recherche linéaire** sur la fonction de Beckmann. Ortúzar et Willumsen décrivent le même mécanisme : le dernier tout-ou-rien fournit une direction de descente. La **MSA** (moyennes successives) utilise la même direction, mais avance d'un pas fixe de 1/k à l'itération k, sans recherche.

Le temps sur chaque lien suit la fonction **BPR**, avec les paramètres habituels de la collection :

`t = t0 · (1 + 0,15 · (v/c)^4)`

où `t0` est le temps en flux libre, `v` le volume et `c` la capacité.

Les faits sur le réseau, d'après le README du TNTP :

- 24 zones et nœuds, 76 liens orientés, 528 paires O/D avec demande et 360 600 déplacements.
- La collection prévient elle-même que le réseau "is not considered as a realistic one".
- Les coordonnées des nœuds ont été générées artificiellement pour reproduire le schéma de l'article.
- La demande de l'article (Tableau 1) est en milliers de véhicules par jour. Dans le TNTP, elle a été multipliée par 100, ce qui équivaut à 0,1 du flux journalier, et peut se lire comme un flux horaire approximatif.
- Les temps en flux libre sont en 0,01 h.
- Il existe d'autres versions, légèrement différentes, du réseau dans d'autres publications. La comparaison ci-dessous se fait donc avec la version TNTP, et non « avec l'article ».

![Réseau de Sioux Falls avec 24 nœuds numérotés et 76 liens orientés dessinés par paires ; l'épaisseur de chaque lien est proportionnelle à sa capacité](/assets/images/posts/desirelines01/1.webp)

*Figure 1. Le réseau. Chaque paire de lignes est une paire de liens de sens opposés. L'épaisseur représente la capacité, et la légende donne quatre valeurs de référence (5 000, 10 000, 20 000 et 25 000).*

La figure 2 montre le même réseau avec la demande par-dessus. Ce sont les **lignes de désir**, le même concept que dans l'[article sur la matrice Origine-Destination](/fr/2026/10/27/matrice-origine-destination-lire-le-tableau-et-quand-empiler.html) : la ligne de désir montre où les gens veulent aller, et l'affectation montre par où ils passent.

![Lignes de désir de Sioux Falls : droites entre les 24 nœuds, d'épaisseur et d'opacité croissantes avec le nombre de déplacements entre chaque paire ; les plus épaisses se concentrent autour du nœud 10](/assets/images/posts/desirelines01/2.webp)

*Figure 2. Lignes de désir. Chaque droite relie une paire de zones, en additionnant les déplacements aller et retour. L'épaisseur est le nombre de déplacements de la paire (légende : 200, 800, 1 600 et 2 400).*

## Desire Lines sur ce sujet

Le panneau **Affectation sur routes** de l'extension propose trois méthodes : AoN, MSA et Frank-Wolfe. FW est la méthode par défaut du panneau, avec 100 itérations et un écart relatif de 0,001. Avant la version 0.7, le réglage par défaut était de 10 itérations de MSA.

La figure 3 est le résultat de FW avec 100 itérations sur le réseau de Sioux Falls.

![Réseau de Sioux Falls avec le flux affecté par Frank-Wolfe en 100 itérations ; l'épaisseur du lien est le volume et la couleur va du gris clair au brun foncé selon le rapport volume/capacité](/assets/images/posts/desirelines01/3.webp)

*Figure 3. Flux affecté par FW en 100 itérations. L'épaisseur est le volume (légende : 2 000, 5 000, 10 000 et 20 000, dans l'unité de la demande du TNTP, lue comme un flux horaire approximatif) et la couleur est le rapport v/c, de 0 à 2,56 sur la barre de couleurs. Le rapport le plus élevé apparaît sur les liens entre les nœuds 6 et 8.*

### Validation contre la solution de référence

Pour chaque lien, l'erreur est `|v − vref| / vref`, avec `vref` tiré de la solution de référence du TNTP (`SiouxFalls_flow.tntp`). Le temps total de trajet du système (TSTT) de référence est de 7 480 225.

| Scénario | Erreur maximale | Erreur moyenne | TSTT | Écart relatif |
|---|---|---|---|---|
| MSA, 10 itérations (ancien réglage par défaut) | 69,6 % | 13,7 % | 9 342 350 | 0,102 |
| MSA, 100 itérations | 8,9 % | 1,5 % | 7 622 065 | 0,0092 |
| Frank-Wolfe, 50 itérations | 5,3 % | 0,96 % | 7 484 340 | 0,0031 |
| **Frank-Wolfe, 100 itérations (réglage par défaut)** | **2,3 %** | **0,46 %** | **7 476 227** | **0,0014** |
| Frank-Wolfe, 300 itérations | 0,71 % | 0,14 % | 7 478 543 | 0,0004 |

La figure 4 met côte à côte l'erreur par lien de l'ancien réglage et du réglage actuel.

![Deux cartes de Sioux Falls côte à côte avec l'erreur par lien : à gauche MSA avec 10 itérations, avec beaucoup de liens en brun foncé ; à droite Frank-Wolfe avec 100 itérations, presque tous en gris clair](/assets/images/posts/desirelines01/4.webp)

*Figure 4. Erreur par lien contre la solution de référence. L'échelle va de 0 à 10 %, et les valeurs supérieures apparaissent dans la couleur de l'extrémité de la barre. À gauche, MSA avec 10 itérations (erreur maximale 69,6 %, moyenne 13,7 %). À droite, Frank-Wolfe avec 100 itérations (erreur maximale 2,3 %, moyenne 0,46 %).*

Un détail sur l'écart. Avec 100 itérations, FW se termine avec un écart de 0,0014, au-dessus de la tolérance de 0,001. Avec le réglage par défaut du panneau, c'est la limite d'itérations qui arrête l'exécution, et non la tolérance. Sur ce réseau, l'écart de FW passe pour la première fois sous 0,001 à l'itération 132. Il ne décroît pas de façon monotone : il oscille d'une itération à l'autre, comme on le voit sur la figure 5.

![Graphique de l'écart relatif en échelle logarithmique contre l'itération k, de 1 à 300, pour MSA en gris et Frank-Wolfe en doré, avec une ligne en pointillés à 10 puissance moins 3](/assets/images/posts/desirelines01/5.webp)

*Figure 5. Convergence. Axe x : itération k. Axe y : écart relatif en échelle logarithmique. La ligne en pointillés marque 10⁻³, la tolérance par défaut du panneau.*

### Combien d'itérations en moins

Plutôt que de reprendre un facteur de la documentation, j'ai mesuré sur les séries d'écart des deux exécutions de 300 itérations :

- FW atteint un écart de 0,0031 à l'itération 50. MSA n'atteint ce niveau qu'à l'itération 297, soit environ 6 fois plus tard.
- FW avec 100 itérations a un écart de 0,0014. MSA, au bout de 300 itérations, est à 0,0031, plus du double, et n'atteint jamais 0,0014 dans les 300.

Ce constat vaut pour ce réseau et pour ce critère (l'écart). Sur d'autres réseaux, le rapport peut changer.

## Limites de Frank-Wolfe

Ortúzar et Willumsen décrivent le comportement que montre la figure 5 : Frank-Wolfe "tends to converge rapidly over early iterations but less so as it starts to approach the optimum", et les flux sur les liens tendent à osciller d'une itération à l'autre, ce qui nuit à la précision finale. Les mêmes auteurs présentent des alternatives qui travaillent dans l'espace des flux par chemin, comme l'algorithme de projection du gradient de Jayakrishnan et al. (1994), et affirment qu'elles ont de meilleures propriétés de convergence sur les grands réseaux congestionnés. Desire Lines propose aujourd'hui AoN, MSA et FW. L'extension n'a pas de méthode fondée sur les chemins, et cet article n'en promet pas.

## Une leçon de préparation des données

L'erreur ne vient pas toujours de l'algorithme. La section 6 de la documentation des méthodes consigne un cas : avec les mêmes données du TNTP et la même configuration, traiter **chaque entité comme une voie à double sens** au lieu d'un sens unique porte l'erreur maximale à 73,6 %, l'erreur moyenne à 19,4 % et le TSTT à 3 743 234, soit environ la moitié de la valeur de référence.

La raison est la capacité. Le réseau du TNTP contient déjà les deux sens sous forme de liens séparés, 38 paires de liens opposés. Si l'extension génère les deux sens pour chaque entité, chaque sens se retrouve avec deux arcs parallèles, de même capacité, et la capacité effective double. Avec le double de capacité, le temps de trajet baisse et le TSTT baisse avec lui.

Dans QGIS, vérifiez le **champ de sens** de la couche routière avant d'affecter. L'extension lit `mao_unica` (elle reconnaît aussi `oneway`, `one_way` et `sentido_unico`). Si la valeur est vraie, elle ne génère que l'arc dans le sens de la géométrie. Si elle est fausse, elle génère les deux sens. Un réseau livré avec un enregistrement par sens doit être marqué comme sens unique.

## Reproduire et vérifier

Les données et le test se trouvent dans le dépôt de l'extension, sur [github.com/d-camargo/desire_lines](https://github.com/d-camargo/desire_lines) : le réseau dans `test/data/sioux_falls` et le test dans `test/test_sioux_falls_ue.py`. Le test exécute FW avec 300 itérations et MSA avec 500, et compare avec la solution de référence, avec des tolérances de 2 % sur l'erreur maximale, 0,5 % sur l'erreur moyenne et 0,5 % sur le TSTT pour FW. Si une modification du code dégrade le résultat, le test échoue. C'est le benchmark comme contrat.

## Étape suivante

Sioux Falls est un laboratoire. L'étape suivante consiste à faire tourner le même moteur sur le réseau réel que fournit GisBR, décrit dans l'[article sur les réseaux de transport et l'affectation](/fr/2026/10/17/gisbr-reseaux-de-transport-routage-affectation.html). C'est le sujet du prochain article.

La version 0.7.1 est disponible dans le dépôt de l'extension sur GitHub, et la [documentation](https://desirelines.dcamargo.com.br) décrit le panneau.

## Références

- Wardrop, J. G. (1952). Some theoretical aspects of road traffic research. *Proceedings of the Institution of Civil Engineers*, Part II, 1, 325-378.
- Beckmann, M., McGuire, C. B., Winsten, C. B. (1956). *Studies in the Economics of Transportation*. Yale University Press.
- Frank, M., Wolfe, P. (1956). An algorithm for quadratic programming. *Naval Research Logistics Quarterly*, 3, 95-110.
- LeBlanc, L. J., Morlok, E. K., Pierskalla, W. P. (1975). An efficient approach to solving the road network equilibrium traffic assignment problem. *Transportation Research*, 9, 309-318.
- Ortúzar, J. de D., Willumsen, L. G. (2011). *Modelling Transport*. Wiley.
- Bar-Gera, H. *Transportation Network Test Problems* (TNTP). Dépôt [bstabler/TransportationNetworks](https://github.com/bstabler/TransportationNetworks), dossier SiouxFalls.
