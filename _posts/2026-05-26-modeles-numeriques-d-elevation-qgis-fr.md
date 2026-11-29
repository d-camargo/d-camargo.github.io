---
layout: post
title: "Modèle numérique d'élévation (MNE) : définition et usage dans QGIS"
description: "Ce qu'est un modèle numérique d'élévation (MNE), la différence entre DSM et DTM, où télécharger SRTM et comment produire des cartes de pente dans QGIS."
lang: fr
ref: modelos-digitais-de-elevacao-qgis
category: "Géomatique"
permalink: /fr/2026/05/26/modeles-numeriques-d-elevation-qgis.html
image: /assets/images/dem_cover.png
---

Le **Modèle numérique d'élévation (MNE ou DEM, *Digital Elevation Model*)** est la représentation numérique continue des altitudes de la surface de la Terre. En génie civil, en ingénierie de l'environnement et en urbanisme, il sert de base de données fondamentale pour les analyses topographiques et la modélisation spatiale.

![Représentation 3D d'un Modèle numérique d'élévation](/assets/images/dem_cover.png)

Structuré sous forme de grille (*raster*), chaque cellule ou pixel d'un MNE stocke une valeur d'élévation précise par rapport au niveau de la mer. À partir de cette matrice, il est possible de dériver une série de produits essentiels pour les projets d'infrastructure.

Dans cet article, nous expliquons les différences entre les modèles de surface et de terrain, nous présentons les principales sources de données mondiales et nous montrons comment télécharger et traiter ces fichiers gratuitement avec QGIS.

## DSM x DTM : quelle est la différence ?

En ingénierie et en géomatique, le MNE se divise en deux variantes essentielles :

*   **Modèle numérique de surface (MNS ou DSM, *Digital Surface Model*) :** Il représente l'élévation du sol augmentée de tous les éléments naturels et artificiels qui se trouvent au-dessus, comme la cime des arbres, les forêts et les bâtiments. C'est l'image de tout ce qui est "par-dessus".
*   **Modèle numérique de terrain (MNT ou DTM, *Digital Terrain Model*) :** Il représente strictement la topographie du sol nu, après suppression numérique de tous les objets et structures situés au-dessus de la surface.

![Illustration montrant la différence entre le Modèle numérique de surface et le Modèle numérique de terrain](/assets/images/dsm_dtm_concept.png)

Dans la pratique de l'ingénierie, les MNT (ou DTM) sont la base des calculs topographiques : ils permettent d'extraire des cartes de pente, de modéliser les écoulements de l'eau, de visualiser le terrain en 3D, d'analyser les bassins versants et d'estimer les volumes de déblai et de remblai dans les ouvrages d'infrastructure.

### Comment le LiDAR parvient-il à "supprimer" la végétation pour créer le MNT (DTM) ?

Ce qui rend le MNT possible vient souvent de la technologie **LiDAR** (*Light Detection and Ranging*). Le LiDAR peut supprimer la végétation numériquement grâce à sa capacité à générer plusieurs retours à partir d'une seule impulsion laser.

Lorsque le capteur émet de la lumière au-dessus d'une forêt, une partie du faisceau laser touche les feuilles et les branches et revient immédiatement (premiers retours). Une autre partie de cette lumière réussit toutefois à passer entre les interstices de la végétation jusqu'à atteindre le sol nu (dernier retour). Le système enregistre tous ces retours en une fraction de seconde et produit un nuage de points 3D très détaillé. Un logiciel filtre ensuite ce nuage en séparant les arbres et les constructions du sol. Une fois la végétation écartée, il ne reste que la topographie réelle du terrain (MNT).

## Où trouver des données d'élévation ?

Les principales sources de données combinent des missions satellitaires à large couverture et des technologies récentes de balayage laser de haute précision.

**Sources mondiales gratuites (les plus classiques) :**
*   **SRTM (*Shuttle Radar Topography Mission*) :** Acquis en 2000 par interférométrie radar (avec deux antennes embarquées sur une navette spatiale). C'est la base la plus populaire au monde, qui propose des modèles d'élévation gratuits avec des résolutions de 30 m et 90 m.
*   **ASTER GDEM et ALOS (AW3D30) :** Ils utilisent des capteurs optiques pour capturer des paires d'images stéréo (images du même lieu sous des angles différents) afin de calculer l'élévation. Ils offrent des données gratuites avec une résolution de 30 m.

**Sources de haute précision (les plus récentes) :**
*   **LiDAR et drones :** Le levé est réalisé par avion, hélicoptère ou drone. Des satellites radar récents, comme TanDEM-X, fournissent aussi des résolutions très élevées (environ 12 mètres) à l'échelle mondiale. Au niveau local, les drones équipés de caméras haute résolution ou de capteurs LiDAR légers sont de plus en plus utilisés pour obtenir des modèles exacts de chantiers. Des données LiDAR et des MNT gratuits sont disponibles sur des plateformes comme **OpenTopography**.

## Tutoriel : télécharger et préparer les données dans QGIS

Pour travailler concrètement avec ces données, QGIS est un bon choix : il est gratuit, open source et lit les formats de MNE les plus courants.

### 1. Comment télécharger des données SRTM depuis OpenTopography dans QGIS

Le moyen le plus pratique d'obtenir des données gratuites passe par les extensions :
1. **Installation de l'extension :** Allez dans *Extensions > Installer/Gérer les extensions*. Recherchez "OpenTopography DEM Downloader" et installez-la.
2. **Création de la clé API :** Créez un compte gratuit sur le portail [OpenTopography](https://portal.opentopography.org). Dans la section *API Key*, demandez votre clé et copiez le code.
3. **Sélection de la zone :** Dans QGIS, zoomez sur votre zone d'intérêt.
4. **Téléchargement :** Ouvrez l'extension, sélectionnez le type de DEM (comme SRTM), définissez l'emprise en cliquant sur "Use Map Canvas Extent", collez votre clé API et cliquez sur *Run*. (Limite maximale de la zone : 4 050 000 km²).

### 2. Découper et reprojeter votre DEM

Avant d'analyser, il est essentiel de préparer la donnée spatiale :
*   **Reprojeter (Warp) :** Allez dans *Raster > Projections > Reprojeter (Warp)*. Sélectionnez le MNE, choisissez le système de coordonnées (CRS) de destination (comme SIRGAS 2000 UTM) et saisissez "-9999" dans le champ "Sans données" (NoData). Exécutez.
*   **Découper (Clip) :** Avec un polygone de votre zone d'étude, allez dans *Raster > Extraction > Découper un raster selon une couche de masque*. Sélectionnez le MNE reprojeté, la couche de masque et exécutez.

## Générer et utiliser des cartes de pente (Slope)

Une fois le MNE prêt, nous pouvons extraire la carte de pente, qui indique l'inclinaison du terrain (l'angle formé entre la surface et un plan horizontal). Elle est généralement exprimée en degrés (0° à 90°) ou en pourcentage.

**Comment la générer dans QGIS :**
Allez dans *Raster > Analyse > Pente (Slope)*. Sélectionnez votre MNE comme fichier d'entrée, choisissez l'emplacement d'enregistrement et exécutez.

**Applications pratiques en ingénierie :**
*   **Analyse de stabilité :** Identifier les versants abrupts exposés aux glissements de terrain.
*   **Modélisation hydrologique :** Prévoir les schémas d'écoulement et cartographier les zones inondables.
*   **Planification de l'usage des sols :** Repérer les zones planes adaptées à la construction, ce qui réduit les coûts de terrassement.

### Classer les pentes avec la Calculatrice raster

Pour faciliter la lecture, on regroupe souvent les angles en "classes" thématiques. Dans la **Calculatrice raster** (*Raster > Calculatrice raster*), on utilise des tests logiques.

Par exemple, pour classer les pentes jusqu'à 10° (Classe 1 - Adapté) et supérieures à 10° (Classe 2 - Inadapté), la formule serait :
`("Slope@1" <= 10) * 1 + ("Slope@1" > 10) * 2`

### Identification des zones à risque

La carte de pente atteint son plein potentiel lorsqu'on la croise avec d'autres couches d'information environnementale (usage des sols, géologie, indices pluviométriques) :
*   **Risque de glissement de terrain :** Zones à forte pente + sols instables + absence de végétation.
*   **Risque d'inondation :** Zones à très faible pente (plaines) + proximité des cours d'eau.

Le résultat est une **carte de zonage des risques**, indispensable pour éviter les constructions en zone dangereuse et planifier des mesures de protection.

---
**Références bibliographiques :**
*   Ramdani, Fatwa. *Exploring the Earth with QGIS: A Guide to Using Satellite Imagery at Its Full Potential* (Springer, 2023).
*   Garg, P.K. *Remote Sensing. Theory and Applications* (Mercury Learning and Information, 2024).
