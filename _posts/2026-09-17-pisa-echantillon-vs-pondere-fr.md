---
layout: post
title: "Ce que le poids d'échantillonnage de PISA fait à la part des écoles publiques du Brésil"
lang: fr
ref: pisa-amostra-vs-ponderado
permalink: /fr/2026/09/17/pisa-echantillon-vs-pondere.html
category: "Général"
image: /assets/images/posts/pisa-amostra-vs-ponderado.webp
---

Le fichier des écoles de PISA 2025 compte 1 053 lignes pour le Brésil. Étendues par le poids d'échantillonnage, ces 1 053 écoles représentent une estimation de 51 846,5 écoles. En comptant ligne par ligne, le réseau public représente 83,57 % de l'échantillon brésilien ; en l'étendant par le poids, il en représente 76,67 %. La donnée est la même, la colonne est la même, et le décalage de -6,90 points de pourcentage entre les deux nombres ne vient d'aucune correction : il vient de l'objet que l'on mesure.

## Le PUF est un échantillon, pas un registre

Le Public Use File de PISA est le fichier que l'OCDE publie avec les écoles et les élèves effectivement enquêtés à chaque cycle. Ce n'est le registre des écoles d'aucun pays. Les 1 053 lignes du Brésil dans le fichier de l'école sont des écoles échantillonnées, et les 30 140 lignes du Brésil dans le fichier de l'élève sont des élèves échantillonnés à l'âge cible de PISA.

Compter des lignes, par conséquent, ce n'est pas compter des écoles. Additionner les lignes d'une catégorie et diviser par le total des lignes répond à une question sur l'échantillon (« quelle fraction des écoles enquêtées est publique ? »), plutôt que sur le pays (« quelle fraction des écoles brésiliennes ayant des élèves de 15 ans est publique ? »). Les deux questions ont des réponses différentes, et la seconde exige le poids.

## Ce que fait le poids

Chaque ligne du PUF porte le poids final du plan d'échantillonnage : `W_NRASCHBWT` dans le fichier de l'école (libellé `FINAL TRIMMED NONRESPONSE ADJUSTED SCHOOL WEIGHT`) et `W_FSTUWT` dans le fichier de l'élève (`FINAL TRIMMED NONRESPONSE ADJUSTED STUDENT WEIGHT`). Le poids indique combien d'unités de la population chaque ligne représente.

Le point important est que ce poids varie d'une ligne à l'autre. Au Brésil, la moyenne est de 49,2369 écoles estimées par école échantillonnée, mais c'est une moyenne, pas une constante : l'échantillon n'est pas autopondéré. Comme les écoles de strates différentes entrent avec des poids différents, la composition de l'échantillon et celle de l'estimation de la population ne coïncident pas. C'est pourquoi la part du réseau public baisse et celle du réseau privé monte quand on remplace le comptage par l'extension : l'échantillon surreprésente le réseau public par rapport au poids qu'il a dans la population estimée des écoles.

## Écoles : les quatre catégories

La question qui classe le réseau est `SC013Q01TA`, à laquelle répond le directeur de l'école. Elle a quatre réponses avec des lignes au Brésil, et les quatre figurent dans le tableau ci-dessous, y compris les deux de non-réponse, car les retirer changerait le dénominateur sans prévenir.

| Réseau (`SC013Q01TA`) | Échantillon | % échantillon | Pondéré (`W_NRASCHBWT`) | % pondéré | Δ pp |
|---|---|---|---|---|---|
| Public | 880 | 83,5708 % | 39 748,7131 | 76,6661 % | -6,9047 |
| Privé | 116 | 11,0161 % | 9 960,6427 | 19,2118 % | +8,1957 |
| Non administré | 43 | 4,0836 % | 1 761,8142 | 3,3981 % | -0,6855 |
| Sans réponse | 14 | 1,3295 % | 375,3325 | 0,7239 % | -0,6056 |
| **Total** | **1 053** | 100 % | **51 846,5025** | 100 % | |

![Graphique à barres groupées : le poids d'échantillonnage réduit la part publique à 76,7 % et élève la part privée à 19,2 %. Échantillon (lignes du PUF) : Public 83,6 %, Privé 11,0 %, Non administré 4,1 %, Sans réponse 1,3 %. Pondéré (poids W_NRASCHBWT) : Public 76,7 %, Privé 19,2 %, Non administré 3,4 %, Sans réponse 0,7 %.](/assets/images/posts/rede_brasil_amostra_vs_ponderado_2025.png)

Le réseau privé est le cas le plus visible : 11,02 % des lignes, 19,21 % de l'estimation étendue, un décalage de 8,20 points de pourcentage. Qui citerait le premier nombre comme « la part des écoles privées du Brésil dans PISA » décrirait l'échantillon de l'OCDE, et non le pays.

## Élèves : le même mécanisme, qui bouge peu

Le même calcul sur le fichier de l'élève, avec le poids `W_FSTUWT`, produit un décalage bien plus faible : les 30 140 lignes du Brésil représentent 2 184 649,9 élèves estimés. La non-réponse sur le sexe au Brésil est nulle, donc les lignes se répartissent seulement en deux catégories.

| Sexe (`ST004D01T`) | Échantillon | % échantillon | Pondéré (`W_FSTUWT`) | % pondéré | Δ pp |
|---|---|---|---|---|---|
| Female | 15 413 | 51,138 % | 1 093 288,3685 | 50,0441 % | -1,0939 |
| Male | 14 727 | 48,862 % | 1 091 361,5331 | 49,9559 % | +1,0939 |
| **Total** | **30 140** | 100 % | **2 184 649,9016** | 100 % | |

Le facteur moyen d'extension est ici de 72,4834 élèves estimés par élève échantillonné, et la composition par sexe se déplace de 1,09 point de pourcentage, contre les 8,20 du réseau privé. La lecture est directe : le poids déplace la composition dans la mesure où la caractéristique observée est corrélée au poids. Sur la dimension du sexe, l'échantillon brésilien est proche de l'autopondération, donc pondérer change peu. Sur la dimension du réseau, il ne l'est pas, et pondérer change beaucoup. Le mécanisme est le même dans les deux cas ; ce qui change, c'est ce qu'il a à déplacer.

## Sur quel dénominateur

Tous les pourcentages ci-dessus sont calculés sur le total des écoles échantillonnées du Brésil, soit 1 053, les 57 qui n'ont pas renseigné le réseau étant incluses dans le dénominateur. Ce choix est déclaré parce qu'il modifie le résultat : sur les seules 996 écoles qui ont renseigné le réseau, la part publique du Brésil dans l'échantillon est de 88,3534 %, et non de 83,5708 %.

C'est déjà un constat enregistré dans cette base. La question du réseau n'est pas administrée dans tous les systèmes : 8 pays et économies ont 100 % des écoles échantillonnées sans réponse à cette question, et au Canada le changement de dénominateur déplace la part publique de 24,65 points de pourcentage. Un pourcentage de réseau public tiré de ce fichier qui ne dit pas sur quel dénominateur il a été calculé est un nombre sans lecture possible.

## Les réserves, sans les adoucir

Cette analyse décrit ce que le poids d'échantillonnage fait à la composition du fichier, et rien d'autre. Six limites, dans l'ordre :

**Le PUF est un échantillon, pas un registre.** Les comptages de lignes portent sur des écoles et des élèves enquêtés par l'OCDE. Aucun nombre de lignes de ce post ne doit être lu comme un total d'établissements ou d'inscriptions du pays.

**Le réseau vient de la déclaration du directeur.** La classification public/privé provient de la réponse à `SC013Q01TA` dans le questionnaire de l'école, et non d'un registre administratif. Elle n'est pas directement comparable à la classification de réseau du Censo Escolar de l'INEP, qui a une autre origine et une autre règle.

**Un seul cycle.** Ces bases couvrent strictement PISA 2025. Toute comparaison ici oppose l'échantillon au pondéré à l'intérieur du même cycle, jamais entre cycles. Comparer avec le cycle précédent de PISA, ou avec un cycle plus ancien, exige de télécharger les fichiers de ce cycle et de refaire l'harmonisation, ce que ces fichiers ne permettent pas à eux seuls.

**Le dénominateur est déclaré, et il compte.** Les pourcentages portent sur le total des écoles échantillonnées, y compris celles qui n'ont pas renseigné le réseau. Sur l'information renseignée, les nombres sont autres, et la section ci-dessus donne les deux.

**La compétence est hors du champ.** Aucun score de PISA n'entre dans cette analyse. Les plausible values n'ont pas été utilisées, et l'estimation officielle de la compétence exige de combiner les dix valeurs et de propager l'erreur d'échantillonnage par les répliques, ce qui est un autre travail.

**L'estimation est ponctuelle, sans erreur-type.** Les poids de réplication que distribue le PUF n'ont pas été utilisés ici. Les totaux et pourcentages pondérés sont des estimations ponctuelles, et ce post n'affirme rien sur leur intervalle de confiance.

## Ce qu'il en reste

Quand le fichier est un échantillon à poids inégaux, compter des lignes et estimer une population sont deux calculs différents sur la même colonne, et les deux sont justes pour des questions différentes. L'arithmétique tombe juste dans les deux cas. Ce que je mesure détermine la réponse. La seule règle est de déclarer ce que l'on a mesuré.

---

*Source : OCDE, PISA 2025 Database. Questionnaire de l'école (`CY09_MS_SCH_PUF.sav`) et questionnaire de l'élève (`CY09_MS_STU_PUF.sav`), tous deux Public Use File du cycle CY09. Les fichiers bruts ont un `sha256` enregistré, et l'analyse, y compris l'extension par les poids `W_NRASCHBWT` et `W_FSTUWT`, est reproductible à partir d'eux.*
