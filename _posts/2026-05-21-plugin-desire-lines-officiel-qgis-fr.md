---
layout: post
title: "Le plugin Desire Lines disponible dans le dépôt officiel de QGIS"
lang: fr
ref: plugin-desire-lines-oficial-qgis
category: "Ingénierie des transports"
permalink: /fr/2026/05/21/plugin-desire-lines-officiel-qgis.html
image: /assets/images/desire_lines_flow_map.png
---

Le plugin Desire Lines fait désormais partie du dépôt officiel des extensions de QGIS. Cette approbation facilite l'installation directement depuis le gestionnaire du logiciel, sans avoir à télécharger de fichiers externes.

![Carte de flux avec Desire Lines](/assets/images/desire_lines_flow_map.png)

## Mises à jour de la version

L'intégration au dépôt officiel s'accompagne d'améliorations techniques du plugin :

* **Correction de bugs :** les défauts signalés dans la version initiale ont été résolus.
* **Stabilité :** des ajustements internes ont amélioré les performances du rendu des géométries de flux.

## Fonctionnalité : lignes de désir

Desire Lines s'adresse aux professionnels de la mobilité urbaine, de la logistique et de l'analyse spatiale qui travaillent avec des matrices de déplacements. L'outil convertit des données tabulaires en géométries visuelles reliant des points d'origine et de destination.

Il faut souligner que le plugin génère des **lignes droites de désir (desire lines)**, et non des itinéraires fondés sur le réseau routier. Il illustre le volume et la direction du flux, et indique l'intention de déplacement sur le territoire. Cette abstraction est utile pour les analyses de demande de transport, les schémas de migration et la distribution.

## Ressources complémentaires

Pour approfondir la compréhension pratique et théorique de l'analyse des flux, j'ai publié deux articles détaillés sur Medium :

1. [**Você sabe o que é uma matriz O-D?**](https://medium.com/@eng.diegocamargo/você-sabe-o-que-é-uma-matriz-o-d-7b66a922018d) : concepts fondamentaux sur les matrices origine-destination et leur rôle dans la planification (en portugais).
2. [**Mapa de fluxo no QGIS com DesireLines**](https://medium.com/@eng.diegocamargo/mapa-de-fluxo-no-qgis-com-desirelines-49591953c173) : tutoriel pas à pas pour générer des cartes de flux avec l'outil (en portugais).

## Comment installer

Dans QGIS, ouvrez le menu **Extensions > Installer/Gérer les extensions**, recherchez **Desire Lines** et cliquez sur Installer.

Pour consulter des informations complémentaires ou signaler des problèmes, rendez-vous sur la [page officielle du plugin dans le dépôt de QGIS](https://plugins.qgis.org/plugins/desire_lines/).
