---
layout: post
title: "Desire Lines 0.3.2 : interface en portugais et compatibilité avec QGIS 4.x (Qt6)"
lang: fr
ref: desire-lines-pt-br-qt6-qgis4
category: "Ingénierie des transports"
permalink: /fr/2026/07/14/desire-lines-pt-br-qt6-qgis4.html
image: /assets/images/desire_lines_flow_map.png
---

L'extension Desire Lines a reçu deux mises à jour qui changent qui peut l'utiliser et où. L'interface est désormais traduite en portugais, et le même paquet fonctionne aussi bien sous QGIS 3.x que sous QGIS 4.x, qui est passé de Qt5 à Qt6.

![Carte de flux avec Desire Lines](/assets/images/desire_lines_flow_map.png)

## Interface en portugais

Les 42 chaînes de l'interface (libellés, messages d'erreur, infobulles de champ) ont été traduites en portugais du Brésil. Il n'y a rien à configurer : l'extension suit la langue définie dans QGIS lui-même. Qui utilise déjà QGIS en portugais voit Desire Lines en portugais automatiquement ; qui préfère l'anglais continue de voir l'interface d'origine, sans aucune option supplémentaire à chercher dans les menus.

## Compatibilité avec QGIS 4.x (Qt6)

QGIS 4 a changé sa base graphique de Qt5 à Qt6, ce qui casse les extensions qui dépendent des énumérations PyQt sans portée (l'ancienne façon de référencer les constantes de la bibliothèque graphique). Desire Lines a été ajusté pour utiliser la syntaxe avec portée, compatible avec les deux versions de Qt, et le fichier de ressources graphiques qui chargeait PyQt5 de façon figée a été supprimé.

Le résultat est un code source unique qui réussit la suite de tests aussi bien sous QGIS 3.44 (Qt5) que sous QGIS 4.2 (Qt6), sans compilations séparées pour chaque version.

## Les coulisses du packaging

Deux correctifs discrets, mais pertinents pour qui installe depuis le dépôt officiel :

* **La traduction est enfin livrée dans le paquet.** Le fichier compilé de la traduction (`.qm`) était hors du contrôle de version par erreur, si bien que les zips publiés ne contenaient jamais l'interface en portugais, alors que les chaînes étaient déjà traduites.
* **Le paquet est passé d'environ 14 Mo à environ 200 Ko.** Le dossier d'exemples (données de démonstration de la RMSP) et les tests automatisés ont quitté le zip publié ; ils restent disponibles dans le dépôt GitHub pour qui veut les reproduire.

## Comment mettre à jour

Dans QGIS, ouvrez **Extensions > Gérer et installer les extensions**, repérez **Desire Lines** et appliquez la mise à jour disponible. Qui installe l'extension pour la première fois la trouve par le même chemin, déjà en version 0.3.2.

Pour suivre le développement ou signaler des problèmes, le code source se trouve dans le [dépôt officiel de Desire Lines sur GitHub](https://github.com/d-camargo/desire_lines).
