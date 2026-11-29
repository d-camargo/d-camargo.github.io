---
layout: post
title: "Desire Lines 0.2.0 : affectation AoN sur réseaux de Delaunay et améliorations d'utilisabilité dans QGIS"
lang: fr
ref: desire-lines-aon-delaunay-qgis
category: "Ingénierie des transports"
permalink: /fr/2026/06/03/desire-lines-aon-delaunay-qgis.html
image: /assets/images/posts/desire_lines_v020.png
---

La nouvelle mise à jour de l'extension Desire Lines (version 0.2.0) apporte des outils d'affectation de flux et des améliorations de l'expérience utilisateur. Le point principal de cette version est la possibilité de réaliser des affectations de type *All-or-Nothing* (Tout ou Rien) sur un réseau structuré à partir de triangulations de Delaunay, ce qui ajoute une couche d'analyse spatiale pour les ingénieurs des transports et les urbanistes.

![Concept de Desire Lines et triangulation de Delaunay dans QGIS](/assets/images/posts/desire_lines_v020.png)

## Affectation AoN (Delaunay) : routage au moindre coût

La principale nouveauté de cette version est l'onglet **AoN (Delaunay)**. Traditionnellement, l'extension reliait origines et destinations par de simples lignes droites. Elle est désormais capable de :

1. Générer automatiquement un **réseau de connexions fondé sur la triangulation de Delaunay** à partir des centroïdes des zones fournies.
2. Affecter la demande de la matrice Origine-Destination (O-D) sur ce réseau nouvellement créé, en canalisant les flux par les chemins de moindre coût (plus courte distance géométrique).

Cette approche convient aux analyses préliminaires de réseau lorsqu'on ne dispose pas d'un maillage routier complet numérisé, et elle permet de comprendre comment le trafic se répartit structurellement sur le territoire.

> L'extension propose aussi l'option **Split by direction**, qui génère des attributs distincts pour chaque sens du flux (`flow_ab` et `flow_ba`), ce qui facilite l'analyse des asymétries dans les schémas de déplacement.

## Exemple pratique : matrice O-D des voyageurs de la RMSP

Pour démontrer l'affectation sur des réseaux de Delaunay, le dépôt de l'extension met à disposition le jeu de données de la **Matrice Origine-Destination des voyageurs de la Région métropolitaine de São Paulo (RMSP)**.

En chargeant les zones de trafic de São Paulo et la matrice de déplacements correspondante, l'extension construit le maillage de Delaunay et répartit le flux de déplacements de façon automatisée. Ce traitement met en évidence les grands axes de déplacement de la métropole, avec la forte demande radiale vers le centre et les flux d'intégration périphériques, de manière légère et rapide, sans la complexité d'un graphe complet des rues.

![Matrice O-D des voyageurs de la Région métropolitaine de São Paulo avec affectation de Delaunay dans QGIS](/assets/images/posts/Delaunay_matriz_od_saopaulo.png)

Les données complètes et les instructions pour reproduire cette carte de flux sont disponibles dans le [dossier d'exemples RMSP du dépôt officiel](https://github.com/d-camargo/desire_lines/tree/main/examples/RMSP).

## Automatisation des systèmes de référence (CRS)

Pour calculer des plus courts chemins et des distances métriques précises, l'extension doit travailler en coordonnées projetées (métriques) et non géographiques (degrés). La version 0.2.0 automatise cette étape :

* **Détection automatique de la zone UTM** locale correspondant aux données saisies.
* **Solution de repli pour les grandes étendues** : si l'analyse couvre une région très vaste (à cheval sur plusieurs zones UTM), l'extension sélectionne automatiquement la projection **SIRGAS 2000 / Brazil Albers (EPSG:10857)**, qui maintient la cohérence métrique des calculs cartographiques sur l'ensemble du territoire national.

## Souplesse des entrées et validation en temps réel

L'utilisabilité a été ajustée pour s'intégrer au flux de travail de QGIS. Désormais, toute couche active dans le panneau du projet peut être sélectionnée directement dans les listes déroulantes d'entrée de l'extension, sans devoir se limiter à des noms de fichiers spécifiques importés.

De plus, l'extension effectue une **validation en temps réel des tables attributaires** et vérifie l'existence des colonnes nécessaires avant le lancement du processus de modélisation. Le fichier GeoPackage produit en sortie est lui aussi entièrement configurable, avec des chemins d'enregistrement clairs et des valeurs par défaut sûres.

## Visualisation simplifiée avec un style gradué

L'analyse visuelle des résultats ne demande aucune configuration manuelle : l'extension applique d'elle-même un style gradué fondé sur l'algorithme **Natural Breaks (Jenks)**. À la fin du traitement, les couches générées sont colorées automatiquement selon le volume de flux affecté, ce qui fait ressortir immédiatement les principaux axes de désir et canaux de trafic. Le style reste 100 % modifiable depuis le panneau de symbologie standard de QGIS.

## Comment installer

La version 0.2.0 de l'extension est disponible au téléchargement et à l'installation manuelle :

1. Téléchargez l'archive `desirelines-0.2.0.zip` directement depuis le dépôt des versions.
2. Dans QGIS, ouvrez le menu **Extensions > Installer/Gérer les extensions**.
3. Choisissez l'option **Installer depuis un ZIP** et pointez vers le fichier téléchargé.

Pour consulter le code source complet ou suivre le développement, rendez-vous sur le dépôt officiel de [Desire Lines sur GitHub](https://github.com/d-camargo/desire_lines).
