---
layout: post
title: "Lecture du territoire : comment diagnostiquer la ville réelle avec des données ouvertes"
lang: fr
ref: leitura-do-territorio-plano-diretor
category: "Urbanisme"
permalink: /fr/2026/06/24/leitura-do-territorio-plano-diretor.html
image: /assets/images/leitura_territorio.webp
---

La Lecture du territoire est l'étape du Plan directeur (*Plano Diretor*) qui remplace la ville idéalisée sur le papier par la ville qui existe. Elle comprend neuf cartographies thématiques qui deviennent un diagnostic, et cet article présente chacune d'elles avec les bases de données ouvertes qui alimentent la carte.

![Cartographies thématiques superposées au maillage d'un territoire municipal](/assets/images/leitura_territorio.webp)

J'ai déjà décrit [les cinq étapes d'élaboration du Plan directeur](/fr/2026/06/24/passo-a-passo-plano-diretor.html) ; la Lecture du territoire est la deuxième, et celle qui dépend le plus de la géomatique. L'objectif est de **spatialiser** les problèmes : croiser les données techniques avec le vécu de la communauté pour établir avec exactitude *où* se produit chaque phénomène.

Cette lecture s'appuie sur deux types de relevés. Les relevés **de base** sont essentiels pour les communes de toute taille et utilisent des données secondaires (recensements de l'IBGE, MapBiomas) ou les registres de la mairie elle-même. Les relevés **complémentaires** ne sont pas obligatoires, mais approfondissent l'analyse et indiquent des pistes plus spécialisées. Les deux exigent un fond cartographique de préférence géoréférencé, organisé selon les cartographies thématiques ci-dessous.

## 1. Cartographie régionale

**De base :** localise le réseau routier régional, les noyaux urbains, les bassins hydrographiques et les unités de conservation à impact régional. **Complémentaire :** identifie les flux et les liens d'emploi, d'éducation et de santé entre communes voisines, ainsi que les infrastructures partagées comme les décharges et les retenues d'eau.

**Sources ouvertes :** l'IBGE (maillages communaux et Base cartographique continue, BCIM) ; l'étude **REGIC** de l'IBGE pour les flux et les liens entre villes ; l'ANA/SNIRH pour les bassins hydrographiques ; le Registre national des unités de conservation (MMA/ICMBio) ; et OpenStreetMap ou le DNIT pour le réseau routier.

## 2. Évolution de l'occupation du territoire

**De base :** à partir de photographies aériennes comparées sur différentes années, cartographie l'avancée de la tache urbaine et les nouvelles occupations rurales, y compris les zones irrégulières. **Complémentaire :** évalue la morphologie de cette occupation (verticalisation, densité bâtie) et l'avancée du front agricole.

**Sources ouvertes :** la série historique de **MapBiomas** (couverture et usage des sols depuis 1985) est la voie la plus directe ; l'INPE/TerraBrasilis pour la déforestation et les incendies ; et les images Sentinel (Copernicus) et Landsat (USGS) pour des compositions propres entre deux dates.

## 3. Caractérisation de la population

**De base :** identifie la concentration de population et la répartit par tranches de revenu, genre, race/couleur et âge, en cartographiant aussi la présence de personnes sans domicile. **Complémentaire :** étudie la perception des habitants sur la sécurité, l'éclairage et l'accès aux services.

**Sources ouvertes :** le **recensement démographique de l'IBGE**, en particulier la Base d'informations par secteur de recensement (le niveau spatial le plus fin disponible) et SIDRA pour les agrégats ; le CadÚnico (MDS) aide à localiser la population à faibles revenus et sans domicile.

## 4. Usage et occupation des sols

**De base :** cartographie la densité de population, les parcelles et terrains vides (vides urbains), le gabarit des constructions, et superpose ces zones au réseau hydrographique et aux zones d'extraction. **Complémentaire :** aborde les résidences de villégiature, les terres publiques, la situation foncière et le profil des façades.

**Sources ouvertes :** les secteurs de recensement de l'IBGE pour la densité ; le cadastre immobilier municipal (IPTU) pour les parcelles et le gabarit ; MapBiomas pour l'usage des sols ; l'ANA/SNIRH pour l'hydrographie ; et le **SIGMINE de l'ANM** pour les concessions et les zones d'extraction minière.

## 5. Conditions d'infrastructure

**De base :** relève la portée et la capacité des réseaux d'eau, d'assainissement, de collecte des déchets, d'éclairage public et des équipements (écoles, hôpitaux, places), en faisant surtout apparaître les *zones non couvertes*. **Complémentaire :** localise le drainage, les défaillances des télécommunications, les points récurrents de dépôt sauvage et les zones d'inondation chronique.

**Sources ouvertes :** le **SNIS** pour l'eau, l'assainissement, les déchets et le drainage ; le CNES/DATASUS pour les établissements de santé ; le Recensement scolaire de l'INEP (et QEdu) pour les écoles ; et les données ouvertes de l'**ANATEL** pour la couverture des télécommunications.

## 6. Système environnemental et services écosystémiques

**De base :** utilise le Registre environnemental rural (CAR) et les images satellites pour localiser les sources, les forêts, les Zones de préservation permanente (APP) et les parcs. **Complémentaire :** cartographie les zones dégradées, les cartes géotechniques et les zones responsables des principaux services écosystémiques de la commune.

**Sources ouvertes :** le **SICAR** (base du CAR, avec les APP, la Réserve légale et l'hydrographie des propriétés) ; MapBiomas et MapBiomas Eau pour la couverture et les ressources hydriques ; et le **Service géologique du Brésil (SGB/CPRM)** pour les cartes géotechniques et de susceptibilité.

## 7. Conditions de mobilité

**De base :** cartographie la hiérarchie du réseau routier, les lignes et arrêts de bus, les zones desservies et non desservies par les transports collectifs, les pistes cyclables et les itinéraires accessibles. **Complémentaire :** cartographie le flux de transport de marchandises et les points où les accidents sont les plus fréquents.

**Sources ouvertes :** **OpenStreetMap** pour la voirie, les pistes cyclables et les équipements ; les flux **GTFS** publiés sur les portails municipaux de données ouvertes pour les transports collectifs ; et, pour les accidents, les portails municipaux ou des États, ou les données ouvertes de la PRF (routes fédérales) et du RENAEST/SENATRAN.

## 8. Conditions de logement

**De base :** spatialise les établissements précaires, les favelas, les logements collectifs insalubres (*cortiços*) et les lotissements irréguliers, en les croisant avec les zones à risque et le déficit de logements. **Complémentaire :** identifie où il y a eu production de logements à bas revenu au cours de la dernière décennie, l'offre de terrains bon marché et le standard de construction de ces logements.

**Sources ouvertes :** les **Agglomérats subnormaux de l'IBGE** pour les favelas et les établissements précaires ; la **Fondation João Pinheiro** pour le déficit de logements communal ; et le SGB/CPRM avec le CEMADEN pour les zones à risque géologique et hydrologique.

## 9. Émissions et risques climatiques

**Complémentaire :** cartographie les principales sources d'émission de gaz à effet de serre (GES) de la commune dans les secteurs de l'énergie, de l'usage des terres, de l'agriculture et de l'élevage, de l'industrie et des déchets, afin d'orienter les actions d'atténuation.

**Sources ouvertes :** le **SEEG** (estimations des émissions par commune et par secteur) ; MapBiomas pour les changements d'usage des terres ; et **AdaptaBrasil (MCTI)** pour les indices de risque et de vulnérabilité climatique.

## De la carte au Tableau de synthèse

La consolidation de ces neuf cartographies, ajoutée aux débats communautaires, produit le **Tableau de synthèse de la Lecture du territoire** : le diagnostic spatial qui indique objectivement où se trouvent les problèmes à traiter à l'étape des propositions. Un rappel pratique : chaque base s'ouvre avec une échelle, un découpage et une date de référence différents ; uniformiser le système de coordonnées, l'année de référence et l'unité territoriale représente la moitié du travail avant qu'une carte ait un sens.

Si vous allez construire le fond cartographique d'une Lecture du territoire et souhaitez échanger sur la façon de croiser ces sources dans QGIS, écrivez-moi par e-mail ([eng.dcamargo@outlook.com.br](mailto:eng.dcamargo@outlook.com.br)) ou par [WhatsApp](https://wa.me/553135653353).

---

### Référence

MINISTÉRIO DO DESENVOLVIMENTO REGIONAL ; MINISTÉRIO DO MEIO AMBIENTE. *Guia para Elaboração e Revisão de Planos Diretores*. [S.l. : s.n., 2022].
