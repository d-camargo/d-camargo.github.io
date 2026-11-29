---
layout: post
title: "SIG-Bus : modifier les horaires d'une ligne GTFS sans ouvrir le .zip"
lang: fr
ref: sig-bus-edicao-gtfs-ajustar-horarios
category: "Ingénierie des transports"
permalink: /fr/2026/08/15/sig-bus-edicao-gtfs-ajustar-horarios.html
image: /assets/images/posts/sig-bus-edicao-gtfs.webp
---

Le flux de BHTrans est chargé dans QGIS, la ligne 3350 est sélectionnée et quelques courses du matin doivent partir dix minutes plus tard. Par la voie manuelle, cela veut dire décompresser le `.zip`, ouvrir un `stop_times.txt` de plusieurs centaines de milliers d'enregistrements, retrouver les bonnes lignes parmi les courses de toute la ville, corriger horaire par horaire sans casser la référence à `trip_id` et `stop_id`, puis recompresser en espérant que le résultat reste un flux valide.

![grille horaire d'une ligne de bus, avec une course décalée mise en évidence](/assets/images/posts/sig-bus-edicao-gtfs.webp)

Planifier l'exploitation sur un standard international permet d'utiliser des outils que personne n'a écrits pour cette ville : le même flux s'ouvre dans QGIS, dans un validateur public ou dans l'application du voyageur. Le prix du standard est sa structure, un ensemble de tables reliées par des clés étrangères, et un horaire modifié à la main dans un fichier texte ne prévient pas quand ce lien se perd. L'onglet **Édition GTFS** de SIG-Bus existe pour cette partie du travail.

## Une copie de travail, pas le flux d'origine

Avant de toucher à un champ, le problème est celui de la sécurité des données. **Entrer en mode édition** clone le GeoPackage d'analyse (`feed.gpkg`) dans une copie de travail isolée, le `feed_edit.gpkg`. Tout ce qui suit se passe dans cette copie, et le flux d'analyse n'est jamais modifié directement.

Cela change le coût d'une erreur. Si une édition est déjà en cours, l'extension demande si vous voulez **Reprendre** là où vous vous étiez arrêté ou **Recommencer** à partir d'un brouillon vierge, et **Abandonner l'édition** supprime le brouillon, ce qui ramène l'onglet à son état initial. Le brouillon reste enregistré jusqu'à ce que vous l'exportiez ou l'abandonniez.

## Pourquoi `stop_times` ne s'ouvre que filtrée

Le goulot d'étranglement de l'édition GTFS dans un SIG est la taille d'une seule table. Dans le flux de Belo Horizonte, le `stop_times.txt` pèse 136 Mo, et dans les gros flux la table atteint des millions d'enregistrements : chargée en entier, elle bloque QGIS. C'est pourquoi les champs **Ligne (route_short_name)** et **Course (trip_id)** deviennent actifs quand `stop_times` est la table choisie, et leur remplissage est obligatoire. Seuls les horaires de cette course entrent dans la session d'édition.

![onglet Édition GTFS de SIG-Bus, avec la table stop_times sélectionnée et les filtres de ligne 3350 et de course renseignés](/assets/images/posts/sigbus02/1.webp)

Le moteur d'édition est hybride, et c'est voulu : l'extension gère le cycle (entrer, filtrer, valider, exporter, abandonner) et c'est la table attributaire de QGIS qui sert à éditer, avec annulation, rétablissement et calculatrice de champs. Les champs d'identifiant et de clé étrangère s'ouvrent en lecture seule, pour que l'intégrité ne soit pas rompue par un clic distrait.

## La ligne entière dans une matrice

Filtrer par course résout la performance et crée une autre limite : la table attributaire montre une course à la fois, et celui qui décide d'un horaire regarde l'intervalle entre les départs, pas une colonne isolée.

Le bouton **Ajuster les horaires** ouvre la ligne entière, avec un onglet par sens (`direction_id` 0 pour l'aller, 1 pour le retour). Les arrêts occupent les lignes et les courses les colonnes ; chaque colonne porte `V1`, `V2`, `V3` avec le premier départ en `HH:MM` juste en dessous, et le `trip_id` dans l'infobulle. Sous la matrice, séparé par un diviseur déplaçable, se trouve le diagramme de blocs de la même ligne.

![fenêtre Ajuster les horaires de la ligne 3350, avec la matrice des arrêts et des courses en haut et le diagramme de blocs en bas](/assets/images/posts/sigbus02/2.webp)

Deux détails de lecture évitent la confusion. Une cellule avec `-` correspond à un arrêt que cette course ne dessert pas : elle reste modifiable, mais ce qui y est saisi est ignoré à l'enregistrement, car la fenêtre ne crée jamais de nouvel arrêt dans une course. Et un horaire après minuit s'écrit en dépassant 24 h (`25:10:00`), comme l'exige le standard.

## Saisir un horaire décale toute la course

Ajuster cellule par cellule reviendrait à remplacer un travail manuel par un autre. La décision de conception qui change cela : saisir un horaire dans une cellule décale la course entière, et les autres horaires suivent en conservant les temps de parcours entre arrêts. Retarder le départ de V7 de dix minutes déplace tous les arrêts suivants de V7.

La sélection est liée entre les deux panneaux : cliquer sur une barre du diagramme place le curseur sur la colonne de cette course dans la matrice, et cliquer sur une cellule sélectionne la course dans le diagramme, si bien que la course repérée sur le graphique se retrouve dans la table sans chercher colonne par colonne. Pour l'ajustement fin, avec une course sélectionnée dans le diagramme, `>` et `<` décalent seulement le départ ou seulement l'arrivée et `+` et `-` décalent la course entière, avec le pas en minutes pris dans le champ **Pas**.

## Appliquer au flux, valider, exporter

Jusqu'ici, aucun fichier n'a été touché : le brouillon vit en mémoire. **Appliquer au flux** valide la grille avant d'écrire (une erreur bloque, un avertissement demande confirmation) et n'écrit que les courses dont les horaires ont changé. Ce qui reste intact compte autant que ce qui change : seuls `arrival_time` et `departure_time` sont réécrits, et le tracé (`shape_id`), les `trip_id`, le `block_id` et le nombre de courses restent tels qu'ils étaient.

Une fois la fenêtre fermée, **Valider** vérifie l'intégrité référentielle et le format des heures, des dates et des coordonnées, en détaillant chaque échec dans le journal de l'extension. **Exporter .zip** relance le validateur, s'interrompt en cas d'erreur fatale, demande confirmation s'il n'y a qu'un avertissement, et reconstruit les coordonnées de `stops.txt` et de `shapes.txt` à partir de la géométrie présente sur la carte. Le résultat est un GTFS standard, qui retourne dans n'importe quel outil capable de lire le format.

Il vaut la peine de situer cela. Les logiciels de gestion du transport public sont souvent chers, fermés et vendus par abonnement, et qui travaille dans une petite mairie finit sans aucun outil. QGIS est déjà sur ces bureaux, et SIG-Bus est une extension libre construite dessus : c'est cette lacune que le projet cherche à combler. Le [dépôt](https://github.com/d-camargo/sig-bus) est ouvert pour l'utiliser, signaler un problème ou contribuer.
