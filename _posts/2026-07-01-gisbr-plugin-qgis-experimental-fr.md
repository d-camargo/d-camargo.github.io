---
layout: post
title: "GisBR : les données spatiales officielles du Brésil directement dans QGIS"
lang: fr
ref: gisbr-plugin-qgis-experimental
category: "Géomatique"
permalink: /fr/2026/07/01/gisbr-plugin-qgis-experimental.html
image: /assets/images/posts/gisbr-cover.webp
---

GisBR, mon nouveau plugin pour QGIS, a été approuvé dans le dépôt officiel des extensions en tant que version expérimentale. Il apporte dans QGIS l'accès « une ligne → une couche » des paquets **geobr** et **censobr**, de l'IPEA, sans exiger que l'utilisateur sache programmer en R ou en Python.

![Icône du plugin GisBR](/assets/images/posts/gisbr-cover.webp)

## Le problème qu'il résout

Quiconque travaille en analyse spatiale au Brésil connaît la routine : pour produire une carte municipale, il faut parcourir le FTP de l'IBGE, repérer le maillage de la bonne année, télécharger l'archive compressée, l'extraire et seulement ensuite la charger dans QGIS. Le paquet geobr a résolu cela avec élégance pour les utilisateurs de R ou de Python : une fonction renvoie la couche prête à l'emploi. Mais une grande partie des professionnels de la géomatique travaille directement dans QGIS et restait en dehors de ce flux.

GisBR comble cette lacune. Chaque géographie de geobr devient un algorithme de la boîte à outils de traitement : l'utilisateur choisit l'année, filtre par État ou par code IBGE et reçoit la couche chargée dans le projet, déjà en SIRGAS 2000 (EPSG:4674). Le cas d'usage qui guide le projet est le travail à l'**échelle municipale** : réunir rapidement les couches officielles d'une commune pour le diagnostic et la planification.

## Ce qui est disponible

La version 0.2.0 comprend **55 algorithmes**, en deux phases. La Phase 1, avec un backend GeoPackage (geobr v1.7.0), couvre 26 géographies organisées en groupes :

* **Division administrative :** pays, régions, États, mésorégions, microrégions, régions intermédiaires et immédiates, communes et chefs-lieux communaux.
* **Recensement :** secteurs censitaires, zones de pondération, grille statistique et quartiers.
* **Urbain et métropolitain :** régions métropolitaines, zones urbanisées, concentrations urbaines et arrangements populationnels.
* **Environnement :** biomes, Amazonie légale, semi-aride, unités de conservation, terres indigènes et zones à risque de catastrophe.
* **Sectoriel :** régions de santé, établissements de santé et écoles.

La Phase 2 ajoute 28 algorithmes `read_*_v2` sur le catalogue Parquet de geobr v2.0.0, avec des données plus récentes (jusqu'en 2022/2025) et des géographies qui n'existent que dans la nouvelle version, comme les **favelas, les bureaux de vote et les terres quilombolas**. L'algorithme **join_censo** complète l'ensemble : il croise les secteurs censitaires de geobr avec les tables démographiques de censobr.

Chaque algorithme accepte les mêmes paramètres : l'année (par défaut la plus récente), un filtre par code IBGE ou sigle d'État, et l'option de géométrie simplifiée, qui accélère l'affichage lorsque la précision du tracé n'est pas critique.

## Décisions techniques

Un choix de conception a orienté le développement : **zéro dépendance externe**. Le plugin utilise uniquement l'API native de QGIS/Qt et la bibliothèque standard de Python. Pas de geopandas, de pandas ni de requests. Cela supprime l'étape d'installation de paquets qui bloque souvent les utilisateurs moins techniques et réduit le risque de conflits avec d'autres plugins. La seule exception est optionnelle : les algorithmes de la Phase 2 lisent le Parquet via le pilote GDAL de QGIS lui-même et, s'il n'est pas disponible, acceptent pyarrow comme solution de repli.

Les téléchargements vont dans un cache sur disque, avec repli automatique : si le serveur de l'IPEA est hors service, le plugin récupère les mêmes fichiers sur un miroir GitHub.

## Où va le projet

Le miroir de geobr est le socle d'un projet plus spécifique : GisBR évolue vers un **système de diagnostic municipal** destiné aux villes qui doivent élaborer ou réviser leur Plan directeur. L'idée est de choisir la commune dans un panneau et de recevoir les bases officielles (transports, drainage et assainissement, démographie, environnement, éducation et santé) déjà découpées selon le polygone communal et organisées dans un GeoPackage. C'est l'automatisation du travail que j'ai décrit dans l'article sur la [lecture du territoire](/fr/2026/06/24/leitura-do-territorio-plano-diretor.html). Cette couche est encore en développement et sera intégrée dans une version future.

## Comment l'installer

Comme il est expérimental, le plugin demande un réglage unique : dans QGIS, ouvrez **Extensions > Installer/gérer les extensions > Paramètres** et cochez **Afficher également les extensions expérimentales**. Cherchez ensuite **GisBR** et cliquez sur Installer.

Le code est ouvert (GPL) et se trouve sur [GitHub](https://github.com/d-camargo/gisbr). Les issues signalant des problèmes ou suggérant de nouvelles géographies sont les bienvenues. La page officielle du plugin se trouve dans le [dépôt QGIS](https://plugins.qgis.org/plugins/gisbr/).
