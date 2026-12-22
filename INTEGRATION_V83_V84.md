# ImmOptima V83 et bêta V84

Sources : `60d7b7750e6c9cf7c105361065d67c19e01474b9`. Compilation : https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/51084439345.

Les versions reprennent les six présentations validées. Le seul ajustement supplémentaire réserve la hauteur de la barre d’aide dans le défilement d’Optimisation, afin de rendre son dernier accès entièrement atteignable sur les petites hauteurs. Les six PNG obtenus après cet ajustement sont identiques octet pour octet aux aperçus acceptés. Les captures refaites à partir des actifs extraits de l’APK signé sont également identiques aux six PNG acceptés. Les données d’exemple sont isolées dans les tests et ne sont pas incluses comme démonstration de l’application.

Le test vérifie les 34 sources du package personnel et les 37 actifs déclarés des deux packages bêta. Les versions bêta conservent leurs services et achats désactivés ; aucun accès personnel n’est intégré à la bêta. Le certificat de signature est identique à celui des versions précédentes. Les contrôles de version (83 et 84), de manifeste, de signature et d’actifs sont effectués dans la compilation.

Contrôles réussis : chaîne complète des modèles et calculs ; régression navigateur (documents, simulations, données manquantes, formulaires, imports/exports, sauvegardes, guidage, actualités et pilotage) ; préparation isolée client/bêta ; compilation et signature des trois livrables ; comparaison des six rendus. Les tests de portée mobile couvrent le défilement naturel des nouvelles synthèses sans imposer l’ancienne présentation compacte. Ils vérifient que les éléments peuvent être atteints sans être masqués par le pied de page. Les fenêtres d’analyse et les calculs existants restent couverts.

Installation client et pilotage natif réussis sur Android 14 et 16. Le parcours général, la recherche d’un bien avec ouverture de son adresse complète, les quittances, la régularisation des charges et les quatre PDF d’états des lieux (entrée/sortie, nu/meublé) ont également réussi sur Android 14 et 16. Les PDF réels sont enregistrés via le spouleur Android et relus ; les signatures sont contrôlées dans le document.

La première exécution du parcours général attendait encore l’adresse complète dans la liste compacte. Le test vérifie maintenant le résultat filtré puis l’adresse dans le récapitulatif du bien. La relance porte sur le même APK signé, identifié par son empreinte ci-dessous, sans recompilation : https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/51087077328. Un blocage du lanceur système Quickstep a interrompu un passage Android 16 ; la capture confirme qu’il s’agissait du lanceur. La nouvelle exécution du seul contrôle concerné a réussi, sans modification de l’application. Les deux contrôles finaux sont au statut success (Android 14 et 16).

Aucun téléversement dans Google Play ni changement du service de production. La référence V24 est conservée.

## Livrables

| Fichier | Octets | SHA-256 |
| --- | ---: | --- |
| ImmOptima-Test-v83.apk | 8235229 | `999345c9552764834303c867ed87cbb3029ae511d425e2854c1821bde4a1c74f` |
| ImmOptima-Client-Beta-v84.apk | 6710802 | `0928b1754dd26699ed709eebc299a869ca524421025f97d9339d05d6223db533` |
| ImmOptima-Beta-Google-Play-v84.aab | 6609815 | `98c75739c76a3ce3d7a2264d6f20200d5b6e18529f3d880184cb8be5b9ccb44a` |

Certificat SHA-256 : `fed154b7a4201230dabe6c08d1365d471d62464dbbc596ca37c383479cbbee35`.
