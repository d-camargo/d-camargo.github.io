---
layout: post
title: "GisBR : des réseaux de transport prêts pour le routage et l'affectation du trafic dans QGIS"
lang: fr
ref: gisbr-redes-transporte-roteamento-alocacao
category: "Ingénierie des transports"
image: /assets/images/posts/gisbr-redes-transporte.webp
permalink: /fr/2026/10/17/gisbr-reseaux-de-transport-routage-affectation.html
---

Pour démarrer un modèle de réseau de transport, la routine habituelle consiste à télécharger le SNV du DNIT (l'agence fédérale brésilienne des routes ; le SNV est le système national de routes), un shapefile du DER (les directions routières des États) et un extrait OSM, chacun dans son format et son système de coordonnées, sans aucun nœud en commun. Ce n'est qu'après avoir reprojeté et raccordé le tout que l'on peut calculer des itinéraires, et un risque demeure : dans le Minas Gerais, 414 des 945 tronçons du DNIT sont marqués `PLA`, une route planifiée qui produirait un itinéraire faux.

![Réseau routier en lignes dorées qui passe de tronçons isolés, à gauche, à un réseau connecté parcouru par un flux de lumière, à droite](/assets/images/posts/gisbr-redes-transporte.webp)

## Le travail qui précède le modèle

Le routage et l'affectation du trafic supposent un graphe : des arcs qui se terminent en nœuds, des nœuds partagés entre arcs voisins, des attributs de vitesse et de longueur. Les données sources n'arrivent pas ainsi. Chaque source a sa géométrie, son SCR et son critère de segmentation, et les extrémités de lignes qui devraient se rejoindre se retrouvent à quelques mètres l'une de l'autre, sans se toucher.

Il y a aussi des doublons. À Contagem, le DNIT répète la géométrie des routes fédérales (BR) qui coïncident : la BR-040 et la BR-135 apparaissent superposées sur 23,5 km. Si cela entre dans le modèle sans traitement, le même tronçon de chaussée est compté deux fois. La collecte, la reprojection et le nettoyage de la topologie occupent la première partie de tout projet de réseau, avant que le premier itinéraire soit calculé.

GisBR, une extension QGIS que je développe, prend en charge cette étape. Les sections suivantes montrent ce qu'elle fournit à la place de chaque opération manuelle.

## Une municipalité, un panneau, un GeoPackage

GisBR fonctionne uniquement avec PyQGIS et la bibliothèque standard de Python, sans `pip install`. Le flux commence dans le panneau de diagnostic : je choisis l'État, puis la municipalité (ou un découpage régional), je coche les sources voulues et je clique sur **Carregar selecionadas** (charger la sélection). Tout sort en SIRGAS 2000 (EPSG:4674), enregistré dans un GeoPackage.

Les sources sont organisées en neuf axes thématiques. Le réseau de transport se trouve dans l'axe **1. Transportes**, qui est le sujet de cet article ; les autres axes suivent le même flux et ne demandent aucun téléchargement séparé. Il existe aussi un mode région métropolitaine, avec les 84 RM du catalogue de l'IBGE (l'institut national de statistique du Brésil), pour les études qui couvrent plus d'une municipalité.

Ce qui compte, c'est ce qui disparaît : la liste de portails à visiter, les formats à convertir et le projet QGIS monté couche par couche.

## Le réseau OSM avec sa vraie topologie

Le réseau OSM arrive avec les ways découpés en arcs aux `node_id` partagés, c'est-à-dire la topologie qu'OSM enregistre déjà lui-même. Les couches `osm_links` et `osm_nodes` contiennent `arc_id`, `from_node` et `to_node`, la composante connexe et le degré du nœud. Pour la modélisation, on trouve `maxspeed`, `velocidade_kmh` et `comprimento_m`. C'est ce qu'exige un graphe, sans étape intermédiaire de construction.

Le réseau peut être véhiculaire ou piéton, et le chargement s'exécute en arrière-plan, avec une barre de progression et un bouton Annuler. Pour une région métropolitaine, le réseau OSM provient d'une base préconstruite, avec vérification sha256 et cache local.

L'[article de juillet sur le réseau OSM](/fr/2026/07/06/gisbr-0-3-2-osm-fim-experimental.html) présentait la première version de cette couche. La topologie a été refaite depuis, et le [guide du réseau OSM](https://gisbr.dcamargo.com.br/guias/vias/) décrit les champs en détail.

## Routes et voies ferrées officielles comme réseau routable

Le réseau interurbain est celui qui donne le plus de travail. À partir de la version 1.2.0, six sources officielles deviennent un réseau routable, chacune avec ses liens, nœuds, problèmes et éléments retirés :

- DNIT/SNV
- DER-MG
- DER-PR
- Siga-GO (réseau routier de l'État de Goiás)
- Ministère de l'Infrastructure (voies ferrées)
- IBGE BC250 (voies ferrées)

Les routes du BC250 sont écartées, car cette couche mélange plusieurs juridictions.

Lors de la construction du réseau, GisBR applique des corrections automatiques : les extrémités à moins de 1 m sont unifiées, une jonction en T à moins de 10 m coupe la ligne cible et y raccorde l'extrémité, et les arcs coïncidents sont fusionnés. C'est le cas des BR répétées de Contagem. Chaque correction est enregistrée avec `severidade=corrigido`, donc rien ne change en silence.

Ce qui n'existe pas sort du réseau. Un tronçon planifié (`PLA`, ou une voie ferrée Planifiée, À l'étude, En construction) va dans la couche des éléments retirés, ce qui supprime d'un coup les 414 tronçons du DNIT qui, dans le MG, donneraient un itinéraire faux. La route fédérale que le DER répète est aussi retirée lorsque le DNIT est coché en même temps : dans le découpage de Contagem, 22 des 44 tronçons du DER-MG étaient fédéraux.

Une limite : les réseaux officiels n'indiquent pas le sens de circulation, le réseau obtenu est donc bidirectionnel.

## Une liste de ce qui ne va pas dans le réseau

Un réseau généré à partir de données réelles comporte des défauts, et l'important est de les trouver avant de lancer le modèle, et non dans le résultat de l'affectation. C'est pourquoi GisBR enregistre, avec les couches de liens et de nœuds, une couche de problèmes (`osm_problemas` pour le réseau OSM) avec type et gravité, que l'on peut filtrer et examiner sur la carte.

Quelques types : `ilha`, un ensemble d'arcs déconnecté du reste, qu'aucun itinéraire n'atteint ; `mao_unica_sem_saida`, où le sens unique piège le flux ; `ponta_quase_conectada`, deux extrémités qui se touchent presque et devraient probablement se joindre ; et `cruzamento_sem_no`, des lignes qui se croisent sans nœud, ce qui peut être une erreur ou un viaduc. Sur les réseaux officiels, ce dernier type est seulement signalé, jamais modifié.

Une extrémité libre, c'est-à-dire l'impasse ordinaire, n'est pas listée, car c'est une situation normale du réseau routier.

## Du réseau au routage et à l'affectation du trafic

Une fois le réseau prêt, la suite dépend de l'étude. Desire Lines, une autre de mes extensions, possède un onglet **Alocação em rodovias** (affectation sur les routes) qui travaille sur le réseau DNIT/SNV plus DER obtenu par GisBR, une dépendance déclarée. La capacité par sens suit le HCM 6e édition, l'affectation peut être tout-ou-rien ou à l'équilibre (MSA, la méthode des moyennes successives, avec la fonction BPR), et le niveau de service découle du rapport v/c. L'accent est mis sur les routes, pas sur la voirie urbaine ; plus de détails sur la [page du projet](/fr/portfolio/desire-lines.html).

[Logis](/fr/2026/08/26/logis-plugin-qgis-coleta-residuos.html) utilise le réseau municipal téléchargé par GisBR dans le panneau Rede Viária pour organiser les tournées de collecte (TSP et CVRP).

Si vous préférez les scripts, vous pouvez appeler le réseau OSM directement depuis Processing, avec l'algorithme `gisbr:osm_network`, qui renvoie `LINKS`, `NODES` et `PROBLEMAS` :

```python
processing.run("gisbr:osm_network", {
    "CODE": "3118601",   # código IBGE do município
    "REDE": 0,           # 0 = veicular
    "LINKS": "TEMPORARY_OUTPUT",
    "NODES": "TEMPORARY_OUTPUT",
    "PROBLEMAS": "TEMPORARY_OUTPUT",
})
```

Pour la demande, GisBR charge les POI d'OSM (`osm_pois`) avec le prédicat d'osm2gmns, et l'algorithme `gisbr:export_poi_gmns` écrit un `poi.csv` dans la disposition d'osm2gmns et de grid2demand.

## Pour commencer

GisBR se trouve dans le [dépôt officiel d'extensions de QGIS](https://plugins.qgis.org/plugins/gisbr/). Le pas à pas est sur la page d'[installation](https://gisbr.dcamargo.com.br/instalacao/), et le code est sur [GitHub](https://github.com/d-camargo/gisbr).

Après l'installation, ouvrez le panneau, choisissez une municipalité et cochez les sources de l'axe Transportes. Le [guide des réseaux de transport](https://gisbr.dcamargo.com.br/guias/redes-transporte/) et la [documentation](https://gisbr.dcamargo.com.br/) expliquent chaque couche (les guides et la documentation sont en portugais). Pour essayer, chargez le réseau de votre municipalité et ouvrez la couche de problèmes avant toute autre chose.
