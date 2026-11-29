---
layout: post
title: "SIG-Bus : de l'interface au rapport PDF"
lang: fr
ref: sig-bus-usabilidade-relatorio
category: "Ingénierie des transports"
permalink: /fr/2026/06/26/sig-bus-utilisabilite-rapport.html
image: /assets/images/posts/sigbus01/1.png
---

L'interface de SIG-Bus est sobre par décision : chaque bouton correspond à une étape du flux d'analyse, et aucun champ ne demande une information que le plugin pourrait déduire seul. Le résultat est un panneau avec peu d'actions, toutes dans l'ordre.

![Écran de saisie des données de SIG-Bus dans QGIS](/assets/images/posts/sigbus01/1.png)

L'image ci-dessus présente l'écran de saisie des données, aussi bien pour les fichiers GTFS que pour les fichiers de demande. Le cas pris comme exemple est celui de la commune de Belo Horizonte, et les données sont disponibles aux liens suivants :

1. [GTFS](https://dados.pbh.gov.br/dataset/gtfs)
2. [Demande par arrêt](https://dados.pbh.gov.br/dataset/estimativa-de-embarque-nos-pontos-de-parada-anterior)

Le bouton **Reconnecter le GeoPackage** s'utilise lorsqu'un projet QGIS contenant toutes les couches existe déjà et qu'il suffit de se reconnecter au plugin pour refaire les filtres.

## L'organisation en deux onglets

L'interface est divisée en **Saisie des données** et **Analyse**. Cette division reflète une asymétrie réelle du travail : la préparation des données se fait une fois par analyse ; filtrer la ligne, allouer et exporter, c'est là que l'utilisateur répète des cycles jusqu'à obtenir le découpage dont il a besoin.

L'onglet **Saisie des données** comporte trois actions en séquence :

1. **Vérifier le GTFS :** valide le flux et, si nécessaire, synthétise le `calendar.txt`. Beaucoup de flux ne fournissent pas ce fichier dans le format conventionnel ; ils utilisent le mode par exception (`calendar_dates`), en enregistrant chaque date d'exploitation individuellement. Le plugin détecte ce cas et produit un calendrier hebdomadaire dérivé des dates réelles d'exploitation, enregistré sous le nom `gtfs_corrigido.zip`.
2. **Charger le GTFS :** convertit les fichiers en un GeoPackage (`feed.gpkg`) et ajoute les couches au projet. Le chargement s'exécute dans un thread d'arrière-plan (`QgsTask`) pour ne pas figer l'interface pendant la lecture du `stop_times.txt`, qui pèse 136 Mo dans le flux de Belo Horizonte.
3. **Insérer le CSV de demande :** importe les données de montées par arrêt du SIU de BHTrans et les stocke dans un second GeoPackage (`sigt.gpkg`).

Le choix du GeoPackage comme format de stockage était délibéré. Contrairement aux couches temporaires ou aux shapefiles, le `.gpkg` persiste entre les sessions et peut être inspecté avec n'importe quel outil SQLite, ce qui simplifie le débogage et rend la donnée exploitable par d'autres systèmes.

![Écran d'analyse de SIG-Bus dans QGIS](/assets/images/posts/sigbus01/2.png)

L'onglet **Analyse** regroupe les étapes de traitement : choisir la ligne, définir la période, allouer la demande et générer le rapport.

## Filtrer et allouer

Dans l'onglet **Analyse**, l'utilisateur renseigne le `route_short_name` de la ligne (ex. : `101`) et choisit l'intervalle de temps (journée complète ou une heure précise, 0 h–23 h). À la validation, trois opérations se déroulent en parallèle :

- Le tracé de la ligne est mis en évidence dans la couche `shapes` par un filtre de sous-ensemble.
- La demande est filtrée pour cette ligne dans la couche `dados_demanda`.
- La couche `horarios_paradas` est construite en arrière-plan : elle joint `stop_times`, `trips` et `stops` pour afficher les horaires de départ et d'arrivée de tous les trajets de la ligne.

![Carte avec les points de demande filtrés pour la ligne sélectionnée](/assets/images/posts/sigbus01/3.png)

Sur la carte ci-dessus, seuls les points de montée de la ligne sélectionnée restent visibles, sur le tracé mis en évidence de l'itinéraire.

**Allouer la demande** génère la couche `tramos_demanda` : un segment par paire d'arrêts consécutifs, avec les champs `embarques`, `passageiros_acum` et `n_viagens`. La charge est calculée par accumulation : les montées à l'arrêt *i* s'ajoutent au total des arrêts précédents. Comme le CSV du SIU n'enregistre que les montées, sans les descentes, le résultat est une **limite supérieure de la charge réelle**, adaptée pour comparer les tronçons d'une même ligne et identifier les segments au plus fort volume.

![Fenêtre du plugin après l'application de l'allocation de la demande](/assets/images/posts/sigbus01/4.png)

Un détail d'implémentation important : les points du SIU n'ont pas de `stop_id`. L'association avec les arrêts GTFS se fait par proximité géographique, mais l'ensemble des candidats est restreint aux arrêts du **shape dominant** de la ligne et du sens sélectionnés, ce qui évite que la jointure spatiale capte des arrêts de lignes parallèles dans le même corridor.

![Zoom sur le tracé : l'épaisseur de la ligne croît avec la charge cumulée par tronçon](/assets/images/posts/sigbus01/5.png)

La symbologie graduée est appliquée automatiquement. En zoomant sur le tracé, la lecture est immédiate : l'épaisseur de chaque tronçon croît avec la charge cumulée, ce qui rend visible l'endroit où la ligne transporte le plus de voyageurs.

## Le rapport PDF

Le bouton **Générer le rapport** exporte un PDF en A4 paysage, avec une page par sens. Chaque page comporte trois éléments :

- **Carte de charge :** symbologie graduée sur `passageiros_acum`, superposée au tracé de la ligne.
- **Carte de clusters :** regroupement K-means des arrêts de montée, généré par `native:kmeansclustering` de QGIS, avec une symbologie par cluster.
- **Diagramme en barres :** montées par arrêt, dessiné directement avec `QPainter` et `QImage`. matplotlib n'est pas disponible dans l'installation standard de QGIS, le diagramme est donc produit par l'API graphique de Qt.

Le rapport utilise `QgsPrintLayout`, l'API d'impression native de QGIS. Ce choix assure la cohérence avec le reste du plugin (sans dépendances externes) et intègre les cartes déjà rendues dans le projet, échelle et symbologie comprises.

---

Le [post précédent de cette série](https://www.dcamargo.com.br/fr/2026/06/16/sig-bus-gtfs-demanda-qgis.html) détaille le modèle d'allocation de la demande et les décisions de structure de données. La prochaine partie couvrira le Diagramme de blocs, l'outil d'allocation de flotte du plugin.

Le dépôt est disponible sur [GitHub](https://github.com/d-camargo/sig-bus). Le flux GTFS de Belo Horizonte pour reproduire les analyses se trouve dans `docs/gtfsfiles.zip`.
