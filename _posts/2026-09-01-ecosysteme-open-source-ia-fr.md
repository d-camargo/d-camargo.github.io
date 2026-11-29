---
layout: post
title: "Personne n'a le temps d'apprendre un logiciel de plus : l'IA et le code ouvert"
lang: fr
ref: ecossistema-open-source-ia
permalink: /fr/2026/09/01/ecosysteme-open-source-ia.html
category: "Général"
image: /assets/images/posts/ecossistema-open-source-ia.webp
---

Le mois dernier, j'avais besoin d'une grille de vol photogrammétrique sur une zone déjà ouverte dans QGIS, avec la limite du terrain et le relief à côté. Il y avait trois issues : apprendre QGroundControl et redessiner le polygone à l'intérieur, sur une image satellite sans aucune de ces couches ; calculer les transects à la main, dans un tableur ; ou lire le code de QGroundControl et amener ce calcul dans QGIS.

![Mur isométrique de boîtes sombres fermées, avec une seule boîte ouverte et éclairée en doré](/assets/images/posts/ecossistema-open-source-ia.webp)

J'ai choisi la troisième, qui a coûté des semaines au lieu des deux après-midi des autres, et qui s'est quand même rentabilisée. La question restante : quand est-il plus utile d'ajouter la fonction au logiciel déjà ouvert que d'en apprendre un de plus ?

## Le compte qui ne tombe pas juste

Le catalogue d'outils ouverts grandit chaque mois : un nouveau plugin dans le dépôt de QGIS, une nouvelle bibliothèque de données géospatiales en Python, une nouvelle application pour valider ou convertir quelque chose. Presque tout est gratuit, et beaucoup d'outils résolvent de vrais problèmes.

Ce qui ne grandit pas, c'est le temps. Chaque nouvel outil demande une courbe d'apprentissage avant de rendre quoi que ce soit : l'installer, comprendre le modèle de données, découvrir où la sortie ne s'accorde pas avec le reste du flux. Cette courbe se paie en heures de travail, prélevées au même endroit que le délai. Le goulot d'étranglement de l'écosystème ouvert aujourd'hui n'est pas l'offre d'outils, mais l'attention disponible à répartir entre ceux qui existent déjà.

## Apprendre l'outil ou demander le résultat

Sequoia a publié dans [Services: The New Software](https://sequoiacap.com/article/services-the-new-software) un argument utile pour lire cette impasse par le bas. Elle distingue le copilote du pilote automatique : le copilote vend l'outil au professionnel, qui continue de répondre du résultat ; le pilote automatique vend directement le résultat à celui qui en a besoin. Le pari repose sur le budget : la dépense en services est de l'ordre de six fois la dépense en outil équivalent.

> "If you sell the tool, you're in a race against the model. But if you sell the work, every improvement makes your service faster, cheaper, and harder to compete with."

L'article regarde du côté de celui qui vend ; du côté de celui qui utilise, la même phrase décrit autre chose. L'ingénieur qui doit livrer la sectorisation de la collecte vendredi ne veut pas le logiciel d'optimisation de tournées, il veut les secteurs. Seulement, l'outil ne disparaît pas quand il sort de la vue : il continue de tourner quelque part, et quelqu'un continue de répondre de ce qu'il a produit.

## Pourquoi le code ouvert raccourcit le chemin

Personnaliser un logiciel fermé n'a qu'une voie : ouvrir un ticket et attendre la feuille de route de l'éditeur, qui ne priorisera pas ce qui intéresse peu de clients.

Avec le code ouvert, on peut lire, modifier et exécuter le même jour. Ce qui a toujours renchéri cette voie, c'est de comprendre la base de code d'autrui avant de toucher à la moindre ligne, et c'est ce prix qui a baissé : je donne le dépôt à l'IA, je demande où se trouve le calcul qui m'intéresse, et la lecture qui prendrait des jours prend un après-midi.

QGC4QGIS en dépend deux fois. Il réimplémente dans QGIS le générateur de grille de QGroundControl, la classe `SurveyComplexItem` : un projet ouvert pour lire l'algorithme, un autre pour recevoir le résultat. Le code en main, modifier le logiciel est devenu rapide ; l'endroit où la modification est livrée est une autre question.

## Faire grandir ce qui est déjà installé

Une nouvelle fonctionnalité peut être livrée comme un site ou une application de plus, que l'utilisateur installe et se met à porter, ou comme une extension du logiciel qu'il a déjà ouvert. La seconde ne demande aucune nouvelle courbe d'apprentissage.

**La donnée est déjà là.** Le plugin travaille sur les couches du projet ouvert, dans le système de coordonnées déjà défini, avec la symbologie déjà ajustée. Une nouvelle application oblige à exporter, convertir et réimporter, et cet aller-retour coûte souvent plus que ce que la fonctionnalité fait économiser. Dans l'[édition des horaires de SIG-Bus](/fr/2026/08/15/sig-bus-edicao-gtfs-ajustar-horarios.html), le flux GTFS est déjà dans QGIS quand le planificateur décide de retarder les trajets du matin.

**La plateforme a déjà résolu le reste.** Qui écrit dans QGIS hérite de la lecture des formats, de la reprojection, de l'édition, de l'impression et de la boîte à outils de traitement sans écrire une ligne de tout cela. En dehors, ce reste devient le projet entier.

**Le gain s'accumule au même endroit.** Trente fonctionnalités réparties dans trente applications se disputent la même attention rare ; les mêmes trente dans QGIS atteignent celui qui a déjà ouvert le programme ce matin.

La limite est claire, et l'ignorer en fait une règle universelle : cela vaut tant que celui qui utilisera le résultat est déjà dans la plateforme. Pour un gestionnaire qui n'a jamais ouvert QGIS, empaqueter l'analyse en plugin ne livre rien, et la page ou le tableau de bord est alors le bon choix.

## Le coût qui apparaît ensuite

Écrire la personnalisation est devenu bon marché. La maintenir, non. Chacune est un fork ou un plugin que quelqu'un porte dans le temps : QGIS passe de la série 3.34 à la 4.x, Qt5 devient Qt6, NumPy 2.x casse un import de GDAL qui fonctionnait depuis des années. L'IA accélère l'écriture, pas la maintenance, parce que maintenir consiste à suivre quatre projets qui n'ont rien convenu entre eux.

C'est la différence entre le script d'un après-midi et le module qui s'installe encore dans deux ans. Avec [Logis](/fr/2026/08/26/logis-plugin-qgis-coleta-residuos.html), entrer dans le dépôt officiel a été le début du travail : chaque nouvelle version de QGIS est une occasion pour que quelque chose casse sur une machine que je n'ai aucun moyen de tester.

## Qui vérifie le résultat

Si la sortie consiste à demander le résultat plutôt qu'à apprendre l'outil, une question demeure : qui s'aperçoit que le résultat est faux ?

La source elle-même donne le vocabulaire, en séparant exécution et jugement. L'IA exécute déjà bien ce qui a des règles définies ; la décision qui dépend de l'expérience et de la responsabilité, pas encore. En transport, l'erreur ne reste pas à l'écran : une sectorisation que le camion ne respecte pas devient des heures supplémentaires et des rues non desservies, et c'est le professionnel qui signe cela.

J'ai déjà écrit ici sur [Linux avec l'IA](/fr/2026/08/03/linux-ia-autonomia-dependencia.html), et le doute y était personnel : que reste-t-il une fois le problème résolu. Ici il est professionnel, parce que celui qui paie l'erreur n'est pas celui qui l'a commise.

## Ce que je fais en pratique

La question que je me pose avant de commencer est toujours la même : est-ce que je veux l'outil ou le résultat ?

Si le résultat est ponctuel, c'est un script jetable, et je n'investis pas une minute pour le rendre présentable. S'il devient routine, il devient plugin de l'outil déjà ouvert, et non quelque chose de nouveau à installer. Là intervient le second test, le plus honnête : pourrais-je maintenir cela sans l'IA à côté ? Quand la réponse est non, ce que j'ai, c'est une dette à échéance indéfinie.

Et, s'il devient plugin, je le publie dans le dépôt officiel au lieu de garder le fork chez moi. Publié, le coût de maintenance apparaît : l'utilisateur ouvre une issue, une nouvelle version casse quelque chose. Gardé, il continue d'exister, mais invisible, et le bénéfice reste immobilisé chez moi.
