---
layout: post
title: "Matrice PA et matrice OD : le même déplacement raconté de deux façons"
lang: fr
ref: matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos
category: "Ingénierie des transports"
image: /assets/images/posts/matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos.webp
permalink: /fr/2026/11/21/matrice-pa-et-matrice-od-le-meme-deplacement-raconte-de-deux-facons.html
---

Deux tableaux peuvent décrire exactement les mêmes déplacements d'une ville et pourtant avoir presque toutes leurs cellules différentes. C'est le cas de la **matrice Production-Attraction (PA)** et de la **matrice Origine-Destination (OD)**. Cet article explique ce que chacune enregistre, pourquoi le modèle de transport utilise les deux et comment passer de l'une à l'autre. Les deux exemples chiffrés viennent d'un document technique du gouvernement britannique et d'un cours de l'Université de Californie à Irvine.

![Illustration isométrique divisée en deux : à gauche, des flèches relient des quartiers résidentiels à des pôles d'emploi ; à droite, des routes, des bus et un train avec des marqueurs d'origine et de destination et des horloges ; au centre, des flèches en cycle représentent la conversion entre les deux matrices](/assets/images/posts/matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos.webp)

## Où ces matrices apparaissent

La planification classique des transports utilise le **modèle à quatre étapes**. La première est la génération des déplacements : combien de déplacements chaque zone produit et attire. Viennent ensuite la distribution (vers où ils vont), le choix modal (par quel mode) et l'affectation (par quelles voies). Le [Transportation Planning Handbook](https://doi.org/10.1002/9781119174660) (p. 239) présente ce modèle comme l'approche la plus utilisée pour la prévision de la demande.

La ville est divisée en **zones d'analyse de trafic (ZAT)**, de petites aires qui servent d'unités de comptage. Une matrice de déplacements est un tableau dont chaque ligne et chaque colonne correspond à une zone. Chaque cellule indique combien de déplacements relient cette paire.

La question qui sépare PA et OD est simple : que représente la ligne du tableau ? Dans la matrice PA, la ligne est la zone où le déplacement est **produit**. Dans la matrice OD, la ligne est la zone d'où le véhicule ou la personne **part physiquement**.

## Matrice PA : ancrée au domicile de la personne qui se déplace

Dans les déplacements **liés au domicile** (en anglais *home-based*, comme domicile-travail ou domicile-école), la production est toujours l'extrémité résidentielle. Peu importe le sens du déplacement : à l'aller vers le travail comme au retour à la maison, la zone de production reste celle où la personne habite. L'**attraction** est l'extrémité de l'activité, comme l'emploi, l'école ou le commerce. La distinction entre les deux formats est traitée dans l'Annexe D de la [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf), un guide technique du ministère des Transports du Royaume-Uni. Le support du cours de planification de l'[UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) l'aborde aussi.

En conséquence, la matrice PA d'une journée entière est fortement **asymétrique**. La cellule résidence vers travail cumule l'aller et le retour de cette paire de zones. La cellule inverse reste avec peu ou rien. Cette asymétrie est une information utile : elle montre le déséquilibre entre quartiers dortoirs et pôles d'emploi.

Il y a une exception. Dans les déplacements **non liés au domicile** (*non-home-based*, comme travail vers restaurant ou magasin vers banque), aucune extrémité n'est le domicile. Dans ce cas, la convention traite l'origine comme production et la destination comme attraction. Ces déplacements naissent donc déjà au format OD ([TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)).

## Matrice OD : géographie, sens et horaire

La matrice OD enregistre le mouvement physique. L'**origine** est le point où le déplacement commence à un moment donné, et la **destination** est le point où il se termine. C'est pourquoi la matrice OD n'a de sens qu'associée à une période : pointe du matin, pointe du soir, heures creuses ou journée entière. Le [Transportation Planning Handbook](https://doi.org/10.1002/9781119174660) (p. 1068) traite aussi la demande comme estimée par période de la journée.

Sur la journée complète, la matrice OD tend vers la **symétrie** : qui va de la zone i vers la zone j le matin revient en général de j vers i l'après-midi. L'exemple à deux zones de la [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf), plus bas, montre cet équilibre. À l'intérieur d'une pointe, en revanche, elle est déséquilibrée et presque unidirectionnelle. L'exercice à cinq zones de l'[UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf), également plus bas, illustre le cas : à la pointe du matin, les déplacements partent uniquement des zones résidentielles.

Une étude de master de [Virginia Tech](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/946a10c8-15a1-470f-8305-16b282041618/content) ajoute une autre différence. Dans le tableau PA, la somme des productions de la région est égale à la somme des attractions. Les matrices OD par période n'ont pas cette propriété.

## Exemple à deux zones

L'exemple didactique de l'Annexe D de la [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf) utilise une région de deux zones. Dans la Zone 1 habitent 10 000 personnes qui travaillent dans la Zone 2. Dans la Zone 2 habitent 1 000 personnes qui travaillent dans la Zone 1. Toutes font un aller et un retour par jour, ce qui donne 22 000 déplacements.

Dans la matrice PA quotidienne, la ligne de la Zone 1 reçoit les 20 000 déplacements de ses habitants (10 000 allers plus 10 000 retours), tous attirés par la Zone 2. La ligne de la Zone 2 reçoit 2 000 déplacements, attirés par la Zone 1.

| PA (jour) | Zone 1 | Zone 2 |
|---|---|---|
| **Zone 1** | 0 | 20 000 |
| **Zone 2** | 2 000 | 0 |

Dans la matrice OD quotidienne, ce qui compte est le sens physique. De 1 vers 2 circulent les 10 000 allers des habitants de la Zone 1 et les 1 000 retours des habitants de la Zone 2 : 11 000 déplacements. De 2 vers 1 circulent les 1 000 allers des habitants de la Zone 2 et les 10 000 retours des habitants de la Zone 1 : également 11 000.

| OD (jour) | Zone 1 | Zone 2 |
|---|---|---|
| **Zone 1** | 0 | 11 000 |
| **Zone 2** | 11 000 | 0 |

Le total est le même dans les deux tableaux (22 000 déplacements). Les cellules internes, en revanche, racontent des histoires différentes : la PA montre qui habite où et travaille où ; l'OD montre combien de trafic passe dans chaque sens.

## Pourquoi le modèle utilise les deux

Les étapes de génération et de distribution travaillent au format PA. La production de chaque zone dépend de données du ménage (population, revenu), et l'attraction dépend de l'usage du sol (emplois, inscriptions scolaires, surface commerciale). Conserver ce lien permet au modèle de répondre aux changements démographiques et d'usage du sol. Le guide britannique de modélisation à demande variable recommande d'opérer au format PA, ou en structure de *tours* (chaînes de déplacements), pour cette raison ([TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)).

L'étape d'affectation du trafic fait l'inverse. Elle charge des véhicules sur les tronçons du réseau routier pour estimer les retards et la congestion. Pour cela, elle doit savoir dans quel sens et à quelle heure chaque déplacement a lieu. Dans la description de [Hoel et coauteurs](https://openlibrary.org/isbn/9780495667896) (p. 637), l'affectation part des paires origine-destination et du taux auquel les véhicules quittent chaque origine au fil du temps. Ces données forment une matrice OD. L'affectation exige donc des matrices OD par période.

Les ouvrages de référence du modèle à quatre étapes décrivent le même passage. Selon [McNally](https://doi.org/10.1108/9780857245670-003) (p. 15), les matrices issues de la distribution sont au format PA. Elles sont converties en OD parce que le choix d'itinéraire exige ce format, avec un ajustement par période de la journée. [Ortúzar et Willumsen](https://doi.org/10.1002/9781119993308) notent le même point : avant l'affectation, la matrice PA doit devenir une matrice OD directionnelle.

Le rapport de la Federal Highway Administration (FHWA) sur la [modélisation multirésolution](https://www.fhwa.dot.gov/publications/research/operations/21082/21082.pdf) relève la même exigence pour l'**affectation dynamique du trafic** (DTA, sigle anglais) et pour la microsimulation. Les deux utilisent des matrices OD variables dans le temps. De ce rapport, seul le résumé a pu être consulté.

## Comment convertir la PA en OD

La conversion est faite juste avant l'affectation, en séparant les déplacements aller et retour par tranche horaire ([TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)). Le support de l'[UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) écrit la règle ainsi :

**T<sub>ij</sub><sup>OD</sup> = PAFactor × T<sub>ij</sub><sup>PA</sup> + APFactor × T<sub>ji</sub><sup>PA</sup>**

Le **PAFactor** est la fraction des déplacements de ce motif qui a lieu dans la période dans le sens aller (de la production vers l'attraction). L'**APFactor** est la fraction qui a lieu dans le sens retour. Le second terme utilise la matrice PA **transposée** (T<sub>ji</sub> à la place de T<sub>ij</sub>). La raison est physique : le retour de la personne qui habite en j et travaille en i est un déplacement de i vers j.

Ces facteurs découlent de la distribution des heures d'aller et de retour. [Ortúzar et Willumsen](https://doi.org/10.1002/9781119993308) observent que cette information s'obtient mieux par une enquête auprès des ménages. Il existe aussi des valeurs de référence. Un [rapport de paramètres de prévision de la demande](https://doi.org/10.17226/14665) (p. 165) présente un tableau de distributions par période de la journée, par motif de déplacement et par sens.

Sur la journée complète, avec aller et retour équilibrés, chaque facteur vaut un demi. En l'appliquant à l'exemple des deux zones : la moitié de 20 000 (10 000) plus la moitié de 2 000 (1 000) donne les 11 000 déplacements de 1 vers 2. Le calcul pour le sens inverse donne la même valeur, ce qui reproduit la matrice OD symétrique.

## Exemple à cinq zones et horaires différents

L'exercice de l'[UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) utilise une région hypothétique de cinq zones. Les zones 3 et 5 sont uniquement résidentielles et produisent 300 et 700 déplacements domicile-travail. Les zones 1, 2 et 4 sont des pôles d'emploi et attirent 450, 250 et 300 déplacements. Comme seules deux zones produisent et seules trois attirent, la matrice PA tient dans un tableau compact de 2x3, avec 1 000 déplacements quotidiens.

À la pointe du matin de l'exercice, le facteur de retour est nul. Il n'y a que des déplacements partant de 3 et 5 vers 1, 2 et 4. Les lignes des zones d'emploi restent donc à zéro dans la matrice OD.

À la pointe du soir, le flux s'inverse presque entièrement : les départs se font depuis 1, 2 et 4 vers 3 et 5. Il reste une petite part d'allers. Pour accueillir ces flux dans les deux sens, la matrice OD a besoin de la structure complète de 5x5. La matrice PA de 2x3 devient une OD de 5x5 différente pour chaque période.

## Des personnes aux véhicules

La distribution produit des **déplacements-personnes**, et l'affectation routière travaille avec des **déplacements-véhicules**. L'étape suivante divise chaque cellule de la matrice OD horaire par le **taux d'occupation moyen des véhicules** (AVO, sigle anglais), qui varie selon le motif. Dans l'exercice de l'[UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf), l'occupation retenue pour domicile-travail est d'environ 1,10 personne par véhicule. Pour les autres motifs liés au domicile, elle est d'environ 1,40.

Les matrices de véhicules commerciaux et de marchandises, qui naissent déjà au format OD, sont additionnées après cette étape. Le manuel du ministère des Transports de la Caroline du Nord ([NCDOT](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf)) décrit cette séparation par classe de véhicule : voitures, camions et semi-remorques. Le même manuel traite de la conversion des volumes quotidiens en matrices horaires. Dans la littérature de la logistique urbaine, [Taniguchi](https://openlibrary.org/isbn/9781482208924) (p. 102) travaille aussi avec des matrices OD de marchandises séparées par type de véhicule.

## Le risque d'ajuster uniquement la matrice OD

Les comptages de trafic sur le terrain et les capteurs automatiques ne mesurent que le flux physique, c'est-à-dire l'information OD. Une technique d'ajustement est l'équilibrage itératif NCHRP 255, décrit par le [NCDOT](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf). Une autre est l'**estimation de matrice OD à partir de comptages** (ODME, sigle anglais). Les deux ajustent la matrice pour reproduire les volumes observés.

L'ajustement a un coût. La [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf) avertit que calibrer directement la matrice OD sur les comptages peut défaire la cohérence avec le comportement que portait la matrice PA. Ce comportement est la relation entre l'endroit où les gens habitent et l'endroit où se trouvent les activités. Une matrice qui colle aux comptages d'aujourd'hui ne garantit pas une bonne prévision pour un scénario avec un autre usage du sol.

## Ce qu'il faut retenir

La matrice PA répond à la question de qui produit et qui attire des déplacements, et alimente donc la génération et la distribution. La matrice OD répond à la question de où et quand le trafic passe, et alimente donc l'affectation. La conversion entre elles dépend de facteurs d'aller et de retour par période et de la transposition de la matrice. Une remarque sur les sources : les deux exemples chiffrés viennent d'un document technique gouvernemental et d'un support de cours, et non d'un article évalué par les pairs. Les ouvrages cités servent d'appui conceptuel. Si vous travaillez avec un modèle de demande, il vaut la peine de vérifier dans quel format se trouve chaque matrice avant de la comparer aux comptages ou de la charger sur le réseau.

## Références

- Department for Transport (2020). *TAG Unit M2.1: Variable Demand Modelling*. UK Government. [Lien](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf).
- Department for Transport (2020). *TAG Unit M2.2: Base Year Demand Matrix Development*. UK Government. [Lien](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf).
- Federal Highway Administration (2021). *Multiresolution Modeling for Traffic Analysis: State-of-Practice and Gap Analysis Report* (FHWA-HRT-21-082). U.S. Department of Transportation. [Lien](https://www.fhwa.dot.gov/publications/research/operations/21082/21082.pdf).
- Hoel, L. A., Garber, N. J., Sadek, A. W. (2011). *Transportation Infrastructure Engineering: A Multimodal Integration*. Cengage Learning. [ISBN 9780495667896](https://openlibrary.org/isbn/9780495667896).
- McNally, M. G. (2007). The Four-Step Model. Dans : *Handbook of Transport Modelling*. Emerald Group Publishing. [DOI](https://doi.org/10.1108/9780857245670-003).
- McNally, M. G. (2024). *CEE 123 Transport Systems 3: Planning & Forecasting, Homework #7: Trip Table Adjustments (Solutions)*. University of California, Irvine. [Lien](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf).
- Meyer, M. D. (dir.) (2016). *Transportation Planning Handbook*. Wiley. [DOI](https://doi.org/10.1002/9781119174660).
- North Carolina Department of Transportation (2019). *Origin-Destination Matrix Volume Development Techniques for the North Carolina Department of Transportation*. NCDOT, Transportation Planning Branch. [Lien](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf).
- Ortúzar, J. de D., Willumsen, L. G. (2011). *Modelling Transport*. Wiley. [DOI](https://doi.org/10.1002/9781119993308).
- Cambridge Systematics et al. (2012). *Travel Demand Forecasting: Parameters and Techniques* (NCHRP Report 716). Transportation Research Board. [DOI](https://doi.org/10.17226/14665).
- Taniguchi, E., Thompson, R. G. (dir.) (2015). *City Logistics: Mapping the Future*. CRC Press. [ISBN 9781482208924](https://openlibrary.org/isbn/9781482208924).
- Virginia Tech (2004). *Origin-Destination Trip Table Generation and Estimation Techniques*. VTechWorks. [Lien](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/946a10c8-15a1-470f-8305-16b282041618/content).
