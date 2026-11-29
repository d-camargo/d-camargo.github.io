---
layout: post
title: "GisBR 0.3.2 : le réseau routier d'OSM et la fin de l'étiquette expérimentale"
lang: fr
ref: gisbr-0-3-2-osm-fim-experimental
category: "Géomatique"
permalink: /fr/2026/07/06/gisbr-0-3-2-osm-fim-experimental.html
image: /assets/images/posts/gisbr-osm-belem.webp
---

Il y a environ deux ans, j'ai échangé avec le professeur Xuesong (Simon) Zhou, de l'Arizona State University, l'un des auteurs d'[osm2gmns](https://github.com/jiawlu/OSM2GMNS), un outil qui transforme les données d'OpenStreetMap en réseaux de transport prêts pour la modélisation. Deux ans plus tard, cette mécanique de liens et de nœuds arrive dans mon plugin : la version 0.3.2 de GisBR télécharge le réseau routier de n'importe quelle commune brésilienne directement depuis OSM. Et c'est la première version publiée sans l'étiquette **expérimental** dans le dépôt officiel de QGIS.

![Réseau routier d'OpenStreetMap téléchargé par GisBR sur la limite communale de Belém (PA), dans QGIS](/assets/images/posts/gisbr-osm-belem.webp)

## La source qui manquait : le réseau de circulation

Le diagnostic municipal de GisBR réunissait déjà 29 sources officielles réparties en 8 axes (transport, assainissement, démographie, environnement, éducation, santé, urbain et politico-administratif), le tout enregistré dans un GeoPackage local. On pouvait cartographier presque tout d'une commune, sauf ses rues. Pour qui travaille en planification des transports, c'est une absence difficile à justifier.

La 0.3.2 comble cette lacune. Le plugin interroge l'API Overpass d'OpenStreetMap, télécharge les voies de la commune choisie et construit deux couches avec une topologie minimale : les **liens** (tronçons de voie) et les **nœuds** (les connexions entre eux). Ce n'est pas un déversement de géométries isolées : c'est un réseau, au sens où l'entend la modélisation des transports.

> **Avertissement :** les voies proviennent d'OpenStreetMap, une base cartographique collaborative, alimentée par des contributeurs bénévoles. La couverture et le niveau de détail varient d'une commune à l'autre : là où la communauté locale est active, le réseau est riche ; là où elle ne l'est pas, des voies ou des attributs peuvent manquer. Vérifiez le résultat avant de l'utiliser dans une analyse.

La mécanique de cet assemblage a une origine déclarée. osm2gmns, de Jiawei Lu et du professeur Zhou, convertit des extraits d'OSM en réseaux au format GMNS (General Modeling Network Specification), la spécification ouverte que la communauté de la modélisation adopte peu à peu pour décrire des réseaux au moyen de fichiers de nœuds et de liens. GisBR applique cette même logique dans QGIS : au lieu de CSV, le résultat devient des couches dans le GeoPackage du diagnostic, en SIRGAS 2000 (EPSG:4674), prêtes pour les 55 algorithmes de Processing du plugin.

Le comportement suit la règle des sources WFS et ArcGIS déjà existantes : si la couche se trouve déjà dans le GeoPackage, le téléchargement est ignoré. Pour retélécharger, il suffit de cocher la case « Actualiser les bases déjà téléchargées ». Plus de requêtes répétées à Overpass par négligence, qui est exactement le type d'usage qui épuise le quota d'un serveur public.

## Le bug du timeout qui n'arrivait jamais

Au milieu de ce travail est apparu le bug le plus agaçant de la version, et il ne se trouvait pas dans le nouveau code. La fonction qui construit la requête Overpass recevait un timeout configurable par source, mais la valeur se perdait en chemin et n'était jamais appliquée à la requête. Cela fonctionnait les bons jours du serveur. Cela échouait les mauvais jours.

La 0.3.2 referme le circuit et, au passage, la gestion des erreurs est devenue plus honnête : une erreur réseau est signalée comme une erreur réseau, et une réponse qui n'est pas un JSON valide devient une exception dédiée (`OverpassError`) avec un message lisible, au lieu d'un traceback cryptique au milieu du panneau.

## Le SSL de Windows

Depuis la 0.3.0, certains utilisateurs de Windows voyaient le chargement des métadonnées de l'IPEA échouer avec une erreur de certificat SSL. Sous Linux, rien. Dans le QGIS de Windows, la validation de la chaîne échouait. La solution de la 0.3.2 : le plugin embarque désormais la chaîne de certificats du serveur de l'IPEA (`core/certs/ipea_chain.pem`) et utilise un repli sûr lorsque la validation standard du système échoue. Sans désactiver la vérification des certificats, sans demander à l'utilisateur de toucher à la configuration de QGIS.

C'était le dernier point qui me retenait avant de retirer l'étiquette expérimentale. Cela n'avait pas de sens de promouvoir un plugin qui plantait sur la plateforme où se trouve la majorité des utilisateurs de QGIS.

La 0.3.2 est déjà disponible dans le dépôt officiel des extensions de QGIS (désormais sans avoir à activer l'option des extensions expérimentales). Le code est sous GPL-3.0 et se trouve sur [GitHub](https://github.com/d-camargo/gisbr). Si le réseau de votre commune paraît étrange, ouvrez une issue : le réseau routier d'OSM est de qualité inégale au Brésil, et ce sont les cas réels qui calibrent l'outil.
