---
layout: post
title: "GisBR 0.4.3 : certificats SSL pour les nouvelles installations de Windows/OSGeo4W"
lang: fr
ref: gisbr-0-4-3-ssl-certificados
category: "Géomatique"
permalink: /fr/2026/07/28/gisbr-0-4-3-ssl-certificados.html
image: /assets/images/posts/gisbr-ssl-certificados.webp
---

Quelqu'un installe QGIS à partir de zéro via OSGeo4W, ouvre GisBR et tente de télécharger n'importe quelle couche officielle. La réponse est `unable to find issuer certificate`. Il ne manque pas de connexion internet et le serveur n'est pas instable : la cause est la chaîne de confiance SSL que le Windows fraîchement installé ne reconnaît pas. La 0.4.3 comble cette lacune, mais c'est la troisième correction d'infrastructure depuis la 0.3.2, et il vaut la peine de raconter les trois.

![Chaîne de certificats refermant le maillon au-dessus de couches cartographiques](/assets/images/posts/gisbr-ssl-certificados.webp)

## Deux corrections silencieuses : 0.4.0 et 0.4.1

Après la 0.3.2, publiée sans l'étiquette expérimentale, deux versions sont sorties sans article dédié, car elles étaient ponctuelles. La 0.4.0 a déclaré une compatibilité explicite avec QGIS 4.x. La 0.4.1 a corrigé un bogue plus subtil : la recherche du répertoire de cache utilisait l'énumération `QStandardPaths.CacheLocation` sans portée, ce qui échoue avec PyQt6 et faisait tomber la liste des communes avec l'erreur générique « catalogue geobr indisponible ». Le même problème touchait la vérification des erreurs réseau d'Overpass. Les deux corrections ont consisté à délimiter correctement l'énumération, en plus de faire afficher par le message d'erreur du catalogue l'exception réelle et de faire basculer le chemin de cache vers le CSV hors ligne embarqué au lieu d'abandonner.

## Le SSL qui ne couvrait que la moitié des cas

Depuis la 0.3.0, GisBR embarquait déjà la chaîne de certificats de l'IPEA pour contourner les échecs SSL sous Windows, mais cette injection était liée au téléchargeur de geobr. C'était logique tant que la seule source HTTPS propre à l'extension était l'IPEA. Le problème est que le diagnostic municipal interroge déjà bien plus de services : WFS et ArcGIS REST de sources comme SICAR, ANA/SNIRH, INDE, SGB et IBAMA, l'API Overpass d'OSM et le fond de carte satellite. Sur les nouvelles installations d'OSGeo4W, sans les certificats racine qu'accumule une installation système plus ancienne, chacun de ces services pouvait échouer avec la même erreur de chaîne de certificat, et aucun ne disposait du repli qui n'existait que pour l'IPEA.

La 0.4.3 déplace cette logique vers un module unique, `core/ssl_support.py`, et applique la même injection de certificats aux connecteurs WFS, ArcGIS REST et Overpass, ainsi qu'à la configuration SSL par défaut utilisée par le fond de carte XYZ. L'extension embarque désormais les racines auto-signées utilisées par le miroir sur GitHub, SICAR, ANA/SNIRH, INDE, SGB, IBAMA, Overpass et le fond de carte satellite, toutes au même endroit au lieu d'être dispersées dans le code.

Important : les certificats sont ajoutés comme des ancres de confiance supplémentaires, et non comme un moyen de contourner la vérification. Aucun réglage de vérification n'est assoupli ; l'extension se met simplement à reconnaître des chaînes que le Windows fraîchement installé ne connaît pas encore. Et quand une requête échoue malgré tout, le message d'erreur inclut désormais l'hôte et l'exception d'origine, et non plus un avertissement générique de « erreur de connexion ».

La 0.4.3 est déjà disponible dans le dépôt officiel d'extensions de QGIS. Le code est sous GPL-3.0 et se trouve sur [GitHub](https://github.com/d-camargo/gisbr). Si vous installez GisBR sur une machine neuve et voyez malgré tout une erreur de certificat sur un service, ouvrez une issue avec l'hôte qui a échoué : il est probable qu'une racine manque dans ce module.
