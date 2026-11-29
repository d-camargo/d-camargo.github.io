---
layout: post
title: "Logis : planification des tournées de collecte des déchets dans QGIS"
lang: fr
ref: logis-plugin-qgis-coleta-residuos
permalink: /fr/2026/08/26/logis-plugin-qgis-coleta-residuos.html
category: "Ingénierie des transports"
image: /assets/images/posts/logis-coleta-residuos.webp
---

Logis, mon nouveau plugin pour QGIS, a été approuvé dans le dépôt officiel des extensions en version **0.1.8**, marquée comme expérimentale. Il regroupe des outils de logistique en trois modules, et c'est celui de la collecte des déchets urbains qui a motivé cet article : sectoriser la commune, tracer le parcours du camion rue par rue et mesurer quelle part du trajet est productive.

![Parcours de collecte des déchets sur un réseau viaire urbain en vue isométrique](/assets/images/posts/logis-coleta-residuos.webp)

## Presque rien de gratuit pour la logistique urbaine

Qui doit planifier une collecte, une livraison ou la localisation d'équipements au Brésil a aujourd'hui deux voies. La première est le logiciel propriétaire d'optimisation de tournées, qui résout le problème et facture une licence annuelle hors du budget de la plupart des petites communes. La seconde est le code de recherche, publié sous forme de script ou de notebook, qui fonctionne mais suppose un environnement Python en place, des dépendances installées et quelqu'un prêt à affronter un traceback.

Le professionnel qui travaille dans QGIS, l'outil standard dans les mairies et dans les petits cabinets de conseil, reste sans porte d'entrée. Logis existe pour occuper cet espace : les 25 algorithmes apparaissent dans la Boîte à outils de traitements comme n'importe quel autre traitement QGIS, avec une couche en entrée, des paramètres et une couche en sortie.

## La collecte des déchets est un problème de tournées sur arcs

La plupart des outils d'itinéraire disponibles résolvent un problème de visite de points : il existe un ensemble d'arrêts aux coordonnées connues, et la question est dans quel ordre les visiter. C'est la formulation du voyageur de commerce et de ses variantes avec capacité, et elle décrit bien une opération de livraison de colis.

La collecte en porte-à-porte ne fonctionne pas ainsi. Le camion ne visite pas des points, il parcourt la longueur de la voie : ce qu'il faut couvrir, c'est la rue entière, et des deux côtés lorsqu'il y a des bacs de part et d'autre. Modéliser chaque immeuble comme un arrêt produit un problème trop grand pour être résolu en temps utile et décrit mal l'opération réelle, où le véhicule avance au ralenti avec les équipiers qui l'accompagnent à pied. La formulation adaptée est celle des tournées sur arcs, qui compte trois cas classiques, tous présents dans le plugin :

* **CPP (Problème du postier chinois) :** parcourir toutes les rues du secteur au moins une fois, en revenant au point de départ, avec la plus petite distance totale. Il convient lorsque tout le réseau du secteur est collecté.
* **RPP (Problème du postier rural) :** seul un sous-ensemble des rues nécessite une collecte, et les autres ne servent que de passage. C'est le cas le plus courant, car les voies sans habitations, les tronçons de route et les rues desservies par un autre secteur ne génèrent pas de déchets.
* **CARP (Tournées sur arcs avec capacité) :** le camion se remplit avant de finir le secteur et doit se décharger. Le parcours cesse d'être un circuit unique et devient une suite de trajets, chacun limité par la capacité du véhicule, avec aller-retour jusqu'à l'exutoire.

## Sectoriser, dimensionner la flotte, mesurer ce qui reste

Tracer la tournée est le milieu du travail, ni le début ni la fin. Le module couvre toute la chaîne, et chaque étape est un algorithme distinct, chaînable dans un modèle graphique.

Tout commence par l'**estimation de la production** : à partir de la population ou des logements associés à chaque tronçon et d'un taux de production par habitant, le plugin répartit la charge attendue sur le réseau viaire. C'est ce poids par arc qui alimente le reste.

Une fois la charge répartie, la **sectorisation** divise la commune en secteurs contigus et équilibrés : chaque secteur reçoit une part comparable de déchets, et les tronçons d'un même secteur sont connectés entre eux, sans îlots isolés de l'autre côté de la ville. La contiguïté et l'équilibre tirent dans des directions opposées, et l'algorithme expose le paramètre qui arbitre entre les deux.

Le **dimensionnement de la flotte** convertit le volume de chaque secteur en nombre de véhicules, en tenant compte de la capacité utile de la benne, du nombre de trajets vers l'exutoire par service et de la durée de travail disponible. La réponse est le nombre de camions qu'exige le plan, variable qui figure dans le contrat de sous-traitance.

Le cycle se referme avec les indicateurs. Le **ratio de deadhead** mesure la fraction du parcours effectuée sans collecter, qui est un pur coût de carburant et d'heures d'équipe. L'**équilibre entre secteurs** montre la dispersion de la charge entre eux. La **couverture par secteur** signale les tronçons producteurs restés hors de toute tournée. La **distance à l'exutoire** mesure ce que paie chaque secteur pour atteindre la décharge ou le centre de transfert. Un plan de collecte ne peut être comparé à un autre que lorsque ces chiffres existent.

## Les deux autres modules

**Logistique urbaine** travaille à l'échelle de la commune à partir du réseau viaire d'OpenStreetMap, avec le même pipeline d'acquisition et de nettoyage que j'ai développé dans GisBR. Ce sont huit algorithmes de diagnostic : densité et connectivité du réseau, circuité moyenne, restriction de circulation des marchandises, densité de la demande, accessibilité gravitaire, centralité d'intermédiarité des arcs et distance de livraison. C'est la couche qui répond à la question de savoir où le réseau est déjà le goulot d'étranglement, avant qu'aucune tournée ne soit tracée.

**Logistique régionale** monte en échelle et utilise des données officielles : la base du SNV/DNIT, les maillages de geobr et les infrastructures de données spatiales des États. Ce sont trois indicateurs du réseau routier : densité, pourcentage revêtu et identification des liaisons critiques, les tronçons dont la suppression coupe le réseau en deux.

Quatre algorithmes transversaux complètent l'ensemble : localisation d'équipements par p-médiane, MCLP et LSCP, et tournées de véhicules avec capacité. Chaque module a son panneau dans QGIS, mais les 25 algorithmes se trouvent aussi dans la Boîte à outils sous le fournisseur `logis`, ce qui permet de les chaîner dans un modèle graphique et d'exécuter l'ensemble du diagnostic par lots.

## Zéro dépendance obligatoire

Le plugin fonctionne avec PyQGIS et la bibliothèque standard de Python, sans rien installer. La construction du graphe et les plus courts chemins utilisent les classes natives de QGIS (`QgsGraph`, `QgsGraphBuilder` et `QgsGraphAnalyzer`), et les heuristiques sont écrites en Python pur : Clarke-Wright et balayage pour les tournées de véhicules, 2-opt pour l'amélioration locale, Teitz-Bart pour la p-médiane et l'appariement des sommets de degré impair, étape qui rend le graphe eulérien dans le postier chinois.

La raison de ce choix est opérationnelle. Installer un paquet Python sur le poste d'une mairie se heurte à des utilisateurs sans droits d'administrateur, à des proxys qui bloquent PyPI et à des politiques informatiques qui ne font pas d'exception pour un plugin. OR-Tools et pyarrow restent exploités lorsqu'ils sont présents, avec importation tardive et repli automatique sur les heuristiques lorsqu'ils ne le sont pas : l'installation standard de QGIS suffit pour tout exécuter.

Le flux suppose SIRGAS 2000 (EPSG:4674) en entrée et en sortie, et la projection métrique n'apparaît que dans les calculs intermédiaires de distance et de surface, sans que l'utilisateur ait à s'en occuper.

## Comment l'installer

Étant expérimental, Logis demande un réglage unique dans QGIS : dans **Extensions > Installer/Gérer les extensions > Paramètres**, cochez **Afficher aussi les extensions expérimentales**. Cherchez ensuite **Logis** et cliquez sur Installer. La version publiée requiert QGIS 3.16 ou supérieur et fonctionne aussi bien avec Qt5 qu'avec Qt6.

La page officielle se trouve dans le [dépôt des extensions de QGIS](https://plugins.qgis.org/plugins/logis). La documentation, avec la description de chaque algorithme et de ses paramètres, est sur [logis.dcamargo.com.br](https://logis.dcamargo.com.br), et le code, sous licence GPL-3.0, est sur [GitHub](https://github.com/d-camargo/logis).

S'agissant d'une version expérimentale, le retour de ceux qui l'utiliseront vaut plus que tous les tests que je pourrais faire seul : signalements d'erreur, couches ayant fait échouer un algorithme ou suggestions d'indicateurs sont les bienvenus dans les issues du dépôt. Il existe aussi une [page du projet dans le portfolio](/fr/portfolio/logis.html), avec l'historique du développement.
