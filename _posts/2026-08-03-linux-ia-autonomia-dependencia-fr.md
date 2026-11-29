---
layout: post
title: "Deux ans de Linux avec l'IA : émancipation ou simple changement de dépendance ?"
lang: fr
ref: linux-ia-autonomia-dependencia
category: "Général"
permalink: /fr/2026/08/03/linux-ia-autonomia-dependencia.html
image: /assets/images/posts/linux-ia-autonomia-dependencia.webp
---

La semaine dernière, l'ordinateur portable a cessé de revenir de la mise en veille. Écran noir, ventilateur en marche, et seul un `Ctrl+Alt+F3` rendait un terminal. J'ai collé la sortie de `journalctl -b -1 -p err` dans une conversation avec l'IA, reçu deux hypothèses classées par probabilité, testé la première, et en vingt minutes j'étais de retour au travail. En 2020, ce même problème m'aurait pris une soirée entière de forum et se serait probablement soldé par une réinstallation.

![Labyrinthe isométrique traversé par un fil doré qui sort du cadre](/assets/images/posts/linux-ia-autonomia-dependencia.webp)

Le gain est réel et je m'en sers tous les jours. Ce que je ne sais pas dire, c'est ce qu'il est : l'IA m'a-t-elle donné l'autonomie que je n'avais pas seul, ou a-t-elle simplement déplacé la dépendance vers un endroit plus confortable ?

## Deux tentatives de Linux, avec des années entre elles

J'avais déjà essayé de migrer auparavant, plus d'une fois. Le schéma était toujours le même : j'installais, tout allait bien pendant deux semaines, puis un problème quelconque apparaissait (carte réseau, pilote vidéo, imprimante) et je tombais sur une recherche qui renvoyait des fils de forum de 2014, une réponse marquée comme solution qui ne fonctionnait pas avec ma version et un commentaire disant « résolu, merci » sans expliquer ce qui avait été fait. Après quelques heures de ce régime, je revenais à l'ancien système.

Cela fait aujourd'hui plus de deux ans que je n'y suis pas revenu. Le poste fixe tourne sous Pop!\_OS et le portable sous Ubuntu, et aucun des deux n'est un projet de week-end : c'est là que le travail se fait. La différence entre ces deux phases est ce que cet article cherche à cerner.

## Ce qui a changé, ce n'est pas le système

Linux s'est amélioré pendant ces années, mais pas au point d'expliquer à lui seul le changement. Les cartes graphiques propriétaires donnent encore du travail, les mises à jour du noyau cassent encore des choses. Ce qui s'est vraiment raccourci, c'est la boucle de diagnostic. Avant, je devais traduire mon erreur dans les termes de quelqu'un qui avait connu un problème semblable, et espérer que la recherche rapproche les deux. Maintenant, je fournis le message d'erreur exact, avec ma distribution et ma version, et je reçois une hypothèse que je peux tester aussitôt. Raté ? Je colle la nouvelle erreur et je continue. La courbe d'apprentissage est devenue plus rapide parce que chaque essai est devenu moins coûteux.

Cela s'accompagne d'une réserve qu'on ne peut pas passer sous silence : l'IA renvoie aussi une commande erronée avec la même assurance qu'une commande correcte. J'ai déjà reçu une option qui n'existe pas dans la version installée et une suggestion de toucher à une partition que je n'aurais pas exécutée sans vérifier. La vérification reste de mon côté, et celui qui ne vérifie pas échange une nuit de forum contre un `rm` mal expliqué.

## Linux pousse vers le logiciel libre

Linux a un effet secondaire que j'ai mis du temps à apprécier. Quand le système est libre, la solution qui apparaît en premier l'est souvent aussi : au lieu d'acheter la licence, on cherche le paquet, le script, l'extension. C'est le même terrain d'où vient une bonne partie de ce que je publie ici, QGIS et Python : celui qui a déjà lu la documentation d'une extension pour résoudre un problème de projection n'est pas dépaysé par la lecture du `man` d'un utilitaire système.

## Émancipation ou changement de dépendance ?

La lecture optimiste a un argument solide. Aujourd'hui, je choisis le système d'exploitation pour ce qu'il fait pour moi, et non pour l'ampleur des dégâts si quelque chose casse. Ce choix n'était pas disponible auparavant : la peur de rester bloqué sur une erreur me maintenait où j'étais. Gagner l'accès à une décision qui était auparavant prohibitive ressemble beaucoup à de l'autonomie.

La lecture méfiante a un argument tout aussi solide. StackOverflow a quitté la scène et l'IA a pris sa place, et la seconde est plus confortable, ce qui la rend plus difficile à voir comme une dépendance. Il existe une différence concrète entre les deux. La réponse du forum était collée au problème de quelqu'un d'autre : le contexte différait du mien, la version était une autre, et j'étais obligé de comprendre assez pour adapter. Ce travail de traduction était ennuyeux et c'était précisément là que j'apprenais. La réponse de l'IA arrive prête pour mon cas exact, ce qui supprime la friction et, avec elle, l'obligation de comprendre.

Je n'ai pas de verdict. Les deux lectures décrivent bien ce qui m'arrive.

## Le critère que j'utilise

Faute de verdict, il reste un test pratique, que j'applique une fois le problème résolu : est-il resté quelque chose de réutilisable, ou seulement une commande collée ? Si demain je sais refaire cela seul, ou au moins savoir où chercher, c'était de l'apprentissage. Si je ne sais même pas dire ce que la commande a fait, le problème s'est simplement écarté de mon chemin.

En pratique, cela donne deux petites habitudes. Demander le pourquoi en même temps que la commande, car l'explication est la partie qui reste. Et vérifier ce que fait la commande avant de l'exécuter, car la vérification est ce qui sépare utiliser d'obéir.

## Le même dilemme en salle de classe

Au CEFET-MG, la question se pose sous une autre forme, avec du code et des travaux rendus, et elle pèse davantage. Je vois une différence importante entre deux usages : celui qui comprend déjà le sujet utilise l'IA pour aller plus vite sur ce qu'il sait déjà faire, et celui qui ne le comprend pas encore s'en sert pour sauter précisément la partie qui enseigne. La commande fonctionne dans les deux cas et le travail rendu est semblable. Ce qui varie, c'est ce qu'il en reste ensuite.

Je n'ai toujours pas de réponse tranchée, ni pour moi ni pour eux. Pour l'instant, j'ai le critère : regarder ce qui reste une fois le problème résolu.
