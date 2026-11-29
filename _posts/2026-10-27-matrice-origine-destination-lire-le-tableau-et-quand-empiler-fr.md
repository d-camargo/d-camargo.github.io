---
layout: post
title: "Matrice Origine-Destination : lire le tableau et savoir quand empiler les données"
description: "Matrice origine destination (O/D) : lire les lignes, colonnes, diagonale et totaux marginaux, et quand empiler les données pour Python, R et QGIS."
lang: fr
ref: matriz-origem-e-destino-como-ler-a-tabela-e-quando-empilhar
category: "Ingénierie des transports"
image: /assets/images/posts/matriz-origem-e-destino-como-ler-a-tabela-e-quando-empilhar.webp
permalink: /fr/2026/10/27/matrice-origine-destination-lire-le-tableau-et-quand-empiler.html
---

Toute étude de demande de transport commence par une question simple : combien de personnes partent de chaque lieu, et où vont-elles ? La **matrice Origine-Destination (O/D)** est le tableau qui contient cette réponse. Dans cet article, j'explique comment elle est construite et comment lire ses lignes, ses colonnes et sa diagonale. Je montre aussi pourquoi les mêmes données sont aujourd'hui souvent stockées dans un autre format, le format empilé.

![Carte de lignes de désir : déplacements de toutes les communes convergeant vers un pôle, avec une épaisseur proportionnelle au flux](/assets/images/posts/matriz-origem-e-destino-como-ler-a-tabela-e-quando-empilhar.webp)

## Avant la matrice : zones et centroïdes

Pour compter les déplacements, on commence par découper le territoire en **zones d'analyse du trafic** (TAZ, de l'anglais *Traffic Analysis Zones*). Chaque zone est une surface traitée comme une unité. Dans le modèle, elle est représentée par un seul point, le **centroïde**, d'où les déplacements « partent » et où ils « arrivent ».

Au Brésil, la référence pratique est l'[enquête Origine-Destination du métro de São Paulo](https://www.metro.sp.gov.br/pesquisa-od/). Dans toute enquête, le choix des zones n'est pas neutre : ce qui reste à l'intérieur d'une zone disparaît de l'analyse entre zones.

## Ce qu'est la matrice O/D

Formellement, la matrice O/D est un tableau carré à double entrée, avec autant de lignes et de colonnes que de zones (n x n). Chaque cellule `T_ij` contient le volume de déplacements qui partent de la zone d'origine `i` et se terminent dans la zone de destination `j`. Ce volume correspond à une période définie ([IPEA](https://repositorio.ipea.gov.br/server/api/core/bitstreams/73062b38-3c78-4aae-9c44-590ab3a3cebd/content)). La période compte : une matrice de l'heure de pointe du matin et une matrice de la journée entière décrivent des phénomènes différents.

La modélisation classique de la demande comporte quatre étapes : génération des déplacements, distribution, choix modal et affectation sur le réseau. La matrice O/D est le produit de la deuxième étape, quand les déplacements générés dans chaque zone sont répartis entre les destinations possibles ([MIT, cours sur le modèle à quatre étapes](https://ocw.mit.edu/courses/1-201j-transportation-systems-analysis-demand-and-economics-fall-2008/a73e9a7cb5edbbd0d0b955ca172c0856_MIT1_201JF08_lec05.pdf)).

## Comment la lire : lignes, colonnes et diagonale

La convention de lecture est stable : **les lignes sont les origines, les colonnes sont les destinations**. Avec trois zones, A, B et C, le tableau se présente ainsi :

| Origine \\ Destination | A | B | C | Total produit |
|---|---|---|---|---|
| **A** | `T_AA` | `T_AB` | `T_AC` | `O_A` |
| **B** | `T_BA` | `T_BB` | `T_BC` | `O_B` |
| **C** | `T_CA` | `T_CB` | `T_CC` | `O_C` |
| **Total attiré** | `D_A` | `D_B` | `D_C` | `T` |

La **diagonale principale** (`T_AA`, `T_BB`, `T_CC`, où l'origine et la destination coïncident) enregistre uniquement les **déplacements intrazonaux** : ceux qui commencent et se terminent dans la même zone. Les autres cellules contiennent les **déplacements interzonaux**. Le [rapport de l'IPEA](https://repositorio.ipea.gov.br/server/api/core/bitstreams/73062b38-3c78-4aae-9c44-590ab3a3cebd/content) attire l'attention sur le poids de ces déplacements retenus dans la diagonale. Ce poids dépend du découpage en zones.

## Les totaux marginaux révèlent les pôles

Additionner une ligne donne le total de déplacements **produits** par la zone d'origine : `O_i = Σ_j T_ij`. Additionner une colonne donne le total de déplacements **attirés** par la zone de destination : `D_j = Σ_i T_ij`. La somme de toutes les cellules est le total de déplacements de la zone d'étude, et elle est la même que l'on additionne les lignes ou les colonnes ([MIT](https://ocw.mit.edu/courses/1-201j-transportation-systems-analysis-demand-and-economics-fall-2008/a73e9a7cb5edbbd0d0b955ca172c0856_MIT1_201JF08_lec05.pdf) ; [TU Delft](https://ocw.tudelft.nl/wp-content/uploads/transportation-lecturenotes.pdf)).

En pratique, ces totaux répondent à une question fréquente de planification : quelles zones génèrent beaucoup de déplacements et lesquelles en attirent beaucoup. En général, les zones génératrices sont des quartiers résidentiels, et les zones attractives sont des pôles d'emploi et de services.

## Production-Attraction n'est pas Origine-Destination

Une distinction prête à confusion. La **matrice Production-Attraction (PA)** organise les déplacements à partir du domicile de la personne qui se déplace, quel que soit le sens du trajet. Ainsi, l'aller vers le travail et le retour à la maison comptent pour la même zone productrice. La **matrice O/D**, elle, est directionnelle et liée à une plage horaire.

C'est pourquoi la matrice O/D de l'heure de pointe du matin est asymétrique, avec un flux fort de la périphérie vers le centre. Celle de la pointe du soir montre le mouvement inverse. Qui utilise une matrice PA comme s'il s'agissait d'une matrice O/D perd cette direction.

## Caler la matrice sur les totaux observés

Une matrice issue d'un échantillon ou d'un modèle concorde rarement avec les comptages réels de trafic ou de voyageurs. Pour concilier les deux, on utilise l'**équilibrage biproportionnel**, connu sous le nom d'*Iterative Proportional Fitting* (IPF) ou méthode de Furness et Fratar. Il remet à l'échelle alternativement les lignes et les colonnes, jusqu'à ce que les totaux marginaux de la matrice convergent vers les volumes observés ([MIT, cours sur l'inférence O/D](https://ocw.mit.edu/courses/1-258j-public-transportation-systems-spring-2017/885a09028bf362983423907d32d179d5_MIT1_258JS17_lec10.pdf) ; [IPEA](https://repositorio.ipea.gov.br/server/api/core/bitstreams/73062b38-3c78-4aae-9c44-590ab3a3cebd/content)).

Une autre famille de méthodes est le **modèle gravitaire à double contrainte**. Il répartit les déplacements selon l'**impédance**, c'est-à-dire le coût pour aller d'une zone à l'autre (temps, distance ou coût généralisé). En même temps, il respecte les totaux de production et d'attraction ([TU Delft](https://ocw.tudelft.nl/wp-content/uploads/transportation-lecturenotes.pdf)). Les mêmes notes de la TU Delft traitent aussi de méthodes qui mettent à jour la matrice à l'aide de facteurs de croissance.

## D'où viennent les données

Les enquêtes ménages décennales, comme celle du [métro de São Paulo](https://www.metro.sp.gov.br/pesquisa-od/), restent la vérité terrain utilisée pour extrapoler statistiquement l'échantillon. Elles sont de plus en plus combinées avec des microdonnées de **billettique électronique** (cartes à puce, les *smart cards*), qui enregistrent chaque montée à bord. Un [mémoire de master de l'École polytechnique de l'Université de São Paulo (USP)](https://teses.usp.br/teses/disponiveis/3/3138/tde-10072024-082128/pt-br.html) montre comment construire des matrices O/D du transport public à partir de ces enregistrements, en enchaînant les déplacements de chaque carte.

Les sources nouvelles apportent leurs propres précautions. Une [étude utilisant des données de réseau cellulaire à Norrköping, en Suède](https://doi.org/10.1155/2020/3267474), a comparé la demande déduite des téléphones mobiles avec le modèle de demande de la commune. La concordance était faible avec le zonage d'origine. Elle est devenue significative quand les déplacements ont été agrégés en un plus petit nombre de zones. Les auteurs ont aussi observé des différences systématiques entre les matrices selon la méthode utilisée pour extraire les déplacements.

## Le format empilé (stacked)

Le tableau n x n est la forme classique de présenter la matrice, mais ce n'est pas la forme la plus pratique pour la stocker. Dans le **format empilé** (aussi appelé format long, ou *tidy*), chaque ligne du tableau est une paire origine-destination. Le flux et les autres attributs se trouvent dans des colonnes explicites :

| origine | destination | déplacements | mode | période |
|---|---|---|---|---|
| A | B | `T_AB` | bus | pointe du matin |
| A | C | `T_AC` | bus | pointe du matin |
| B | A | `T_BA` | voiture | pointe du matin |

Le [rapport de la Federal Highway Administration (FHWA)](https://www.fhwa.dot.gov/policyinformation/analysisframework/docs/long-distance_model_implementation_report_final.pdf) documente ce passage entre les données tabulaires d'enquête et les fichiers de matrice utilisés par des logiciels comme TransCAD. Le format empilé s'intègre directement aux bases de données relationnelles et aux bibliothèques de science des données comme Pandas, GeoPandas et dplyr. Il permet aussi de supprimer les paires sans déplacement, au lieu de stocker une cellule à zéro.

De plus, le format empilé est l'entrée naturelle pour générer des **lignes de désir** dans QGIS. Chaque ligne du tableau devient un segment reliant deux centroïdes, avec une épaisseur proportionnelle au flux.

La forme même de la matrice fait l'objet de discussions dans la recherche. Un [article de l'IEEE Transactions on Intelligent Transportation Systems](https://doi.org/10.1109/tits.2019.2924971) soutient que la matrice O/D traditionnelle peut perdre de l'information géographique. Comme alternative, les auteurs proposent une autre structure, le tenseur O/D, pour alimenter des modèles de prévision.

Une limite de cet article : le matériel que j'ai réuni ne contient pas de mesure du coût en mémoire ou en calcul de chaque format. Je ne compare donc pas les performances ici, seulement l'organisation des données.

## À retenir

Quand vous ouvrez une matrice O/D, vérifiez quatre points :

- le zonage utilisé ;
- la période couverte ;
- si le tableau est PA ou O/D ;
- si les totaux marginaux ont été calés sur des comptages observés.

Si l'étape suivante est une analyse en Python, en R ou dans un système d'information géographique, stockez les données au format empilé. Gardez le tableau n x n pour le moment de la présentation.

## De la matrice aux lignes de désir : l'extension Desire Lines

C'est pour cette dernière étape que j'ai développé **Desire Lines**, une extension qui construit des lignes de désir à partir d'une matrice O/D. Elle fonctionne avec les deux versions abordées dans cet article : le tableau n x n et le format empilé. La matrice peut ainsi être chargée dans le format sous lequel elle vous est parvenue, et chaque paire origine-destination devient une ligne reliant deux centroïdes.
