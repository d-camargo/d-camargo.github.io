---
layout: post
title: "SIG-Bus : lecture de GTFS et intégration de la demande de voyageurs dans QGIS"
lang: fr
ref: sig-bus-gtfs-demanda-qgis
category: "Ingénierie des transports"
permalink: /fr/2026/06/16/sig-bus-gtfs-demanda-qgis.html
image: /assets/images/posts/sig_bus_mapa_carga.png
---

SIG-Bus a un objectif bien délimité : lire des flux GTFS dans QGIS, les croiser avec les données de montées par arrêt et produire des rapports synthétiques par ligne, sans dépendance externe autre que QGIS lui-même. Le projet est né comme un PIBIC au CEFET-MG en 2020 (avec la candidature à l'appel déposée en 2019) et a été présenté à la Semaine de la science et de la technologie en 2025.

![SIG-Bus : carte de charge des voyageurs par tronçon dans QGIS](/assets/images/posts/sig_bus_mapa_carga.png)

## Le problème d'intégration

QGIS n'offre pas de prise en charge native de GTFS au-delà de la lecture basique des géométries. Analyser un réseau de bus exige de croiser trois informations qui vivent dans des sources distinctes : la géométrie des itinéraires, les horaires programmés et la demande réelle de voyageurs. Sans outil dédié, rassembler tout cela est un travail manuel et répétitif.

Les données de montées sont disponibles sur le [portail de données ouvertes de la Mairie de Belo Horizonte](https://dados.pbh.gov.br/dataset/estimativa-de-embarque-nos-pontos-de-parada), au format CSV, avec des coordonnées et des codes de ligne propres. Ces identifiants ne coïncident pas directement avec ceux du flux GTFS. Construire ce lien spatial de manière fiable, sans générer d'associations erronées avec des itinéraires parallèles, a été le cœur technique du travail.

## Comment fonctionne l'extension

SIG-Bus organise le flux en six étapes séquentielles :

1. **Vérification du GTFS :** valide l'intégrité du flux et génère des calendriers synthétiques lorsque le fichier `calendar.txt` est absent.
2. **Importation GTFS :** convertit les fichiers en GeoPackage, en créant des couches spatiales d'arrêts, de géométries d'itinéraire et de voyages, avec des index optimisés pour la requête.
3. **Importation de la demande :** charge le CSV des montées et rattache les points de demande aux arrêts GTFS par jointure spatiale, restreinte au schéma de service dominant de la ligne pour éviter les faux positifs.
4. **Sélection de l'itinéraire et de la période :** l'utilisateur choisit la ligne et la tranche horaire (journée complète ou heure précise, de 0 h à 23 h).
5. **Affectation de la demande :** génère la couche `tramos_demanda` avec la charge cumulée et le nombre de voyages par tronçon.
6. **Visualisation :** des styles gradués sont appliqués automatiquement, en mettant en évidence les tronçons de plus fort volume.

## La couche des horaires par arrêt

Lorsqu'on filtre une ligne, l'extension génère automatiquement la couche **`horarios_paradas`**, une couche de points contenant les horaires de tous les voyages de l'itinéraire sélectionné.

Pour chaque arrêt, la couche enregistre :

- `arrival_time` et `departure_time`
- `stop_sequence` et `stop_name`
- `trip_id`, `shape_id` et `direction_id`

La couche est construite par une jointure directe entre les tables `stop_times`, `trips` et `stops` dans la base GeoPackage, indexée par `trip_id`. Elle permet de visualiser la répartition des services au cours de la journée, d'identifier les arrêts aux intervalles irréguliers ou de vérifier la couverture horaire d'une ligne précise.

> Comme toutes les couches de SIG-Bus, `horarios_paradas` est basée en mémoire et doit être régénérée après la réouverture de QGIS.

## Affectation de la demande par tronçon

La couche `tramos_demanda` est le principal produit analytique de l'extension. La charge sur chaque tronçon est calculée par **conservation du flux** : les montées à l'arrêt *i* s'ajoutent à la charge du tronçon précédent.

Comme les données de billettique n'enregistrent que les montées, sans les descentes, la méthode suppose que tous les voyageurs descendent au terminus. Cela produit une **borne supérieure de l'occupation réelle**, adaptée pour :

- La comparaison relative entre les tronçons d'une même ligne
- L'identification des segments les plus chargés par période
- L'analyse de la répartition horaire de la demande

Le fichier `METHODS.md` du dépôt détaille les hypothèses, les cas limites et les recommandations d'interprétation.

## Semaine C&T 2025 et état actuel

Le projet a été présenté à la Semaine de la science et de la technologie du CEFET-MG en 2025. Après cette version, deux ajouts ont été intégrés : la **catégorisation des tronçons par cluster de demande**, avec application automatique de styles gradués, et la **génération d'un rapport PDF** comportant deux cartes (charge cumulée et regroupement par cluster) superposées à la géométrie de l'itinéraire.

Le dépôt complet se trouve sur [GitHub](https://github.com/d-camargo/sig-bus). Tous les tests ont été réalisés avec le flux GTFS réel de la ville de Belo Horizonte, et le fichier `docs/gtfsfiles.zip` contient ces mêmes données pour ceux qui souhaitent reproduire les analyses.

Si vous souhaitez essayer l'extension et que vous n'avez pas le fichier sous la main, je peux vous envoyer le `.zip` directement. Il suffit de le demander par e-mail ([eng.dcamargo@outlook.com.br](mailto:eng.dcamargo@outlook.com.br)) ou par [WhatsApp](https://wa.me/553135653353) (+55 31 3565-3353).
