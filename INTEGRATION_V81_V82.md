# ImmOptima V81 / bêta V82 — présentations validées

Sources de compilation : `872f21b6320ec758612ad0b7aa4cd3cc36ca3f30`.
Compilation et vérification : https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/50998688547.

## Choix intégrés

- Dashboard mix A+B : bloc bleu nuit « Votre suivi du mois », compteur issu des encaissements renseignés, bouton turquoise « Faire le point », carte actualités avec visuel, quatre indicateurs en lignes. Les mêmes analyses et leurs courbes restent accessibles en ouvrant ces indicateurs.
- Biens A : étape principale sur fond bleu nuit. Le rappel identique dans la première fiche concernée est masqué pour éviter sa répétition ; les autres prochaines étapes, les menus et tous les accès aux biens restent disponibles.
- Banque A : synthèse, action PDF sur fond bleu nuit, quatre chiffres en grille 2×2, liste des biens incluse, aide et financements existants. La composition des exports est conservée.
- Marché A : estimation dominante, contexte DVF, écart et actualisation accessibles. Le bouton d’actualisation reste dans un conteneur stable lors des nouvelles analyses pour conserver ses événements.
- Optimisation A : action d’analyse distincte du résultat. Une analyse non calculée est distinguée d’une analyse sans opportunité détectée ; le zéro n’est pas présenté comme un gain positif.
- Actualités A : filtres par puces, cartes courtes avec vignettes décoratives, source et date visibles, résumé complet à déplier. La fréquence, les détails d’actualisation et les sources sont rangés derrière les réglages. La collecte, le cache et la validation des liens restent identiques.

Les visuels réutilisent l’image immobilière de marque déjà présente dans l’application. Ils sont illustratifs et ne représentent pas une photographie du bien ou du contenu de chaque publication. Aucun nouveau transfert du patrimoine vers un éditeur n’est ajouté.

## Adaptation mobile

Les vues usuelles conservent une synthèse compacte. Sur les écrans de hauteur inférieure ou égale à 700 pixels CSS, le contenu peut défiler verticalement pour maintenir la lisibilité et l’accès à l’aide, aux chiffres et aux actions au-dessus de la navigation fixe. Les listes longues restent à défilement interne sur les vues de hauteur normale.

## Vérification

- Contrôle local des six présentations, filtres, réglages, résumés, analyses, financements, aide et menus ; largeurs 320/360/393/430/800 et petites hauteurs 568/640. Le parcours de présentation ne modifie pas le patrimoine.
- Régression navigateur complète réussie : calculs, simulations, données manquantes, formulaires, sauvegardes, fichiers, import/export, documents locatifs, navigation et comparaison de loyers.
- Contrôles locaux réussis du fil d’actualités, du parcours de première utilisation, des accès guidés et du pilotage locatif (versements, échéances, justificatifs et dossier complet).
- Préparation isolée des versions client/bêta réussie, achats désactivés et aucun contournement personnel dans la bêta.
- Compilation et signatures réussies. Les actifs du test et de la bêta ont été comparés aux sources ; les 37 actifs déclarés sont vérifiés dans la bêta APK et AAB.
- Certificat de signature SHA-256 du test et de la bêta APK : `fed154b7a4201230dabe6c08d1365d471d62464dbbc596ca37c383479cbbee35`, identique aux versions de test précédentes.
- Bêta client : installation et contrôles natifs réussis sur Android 14 et 16.
- Pilotage natif : parcours réussis sur Android 14 et 16.
- Le premier contrôle général natif a révélé une course dans le test : le défilement était demandé avant la fin de l’ouverture du panneau de loyers. Le test réajuste désormais le défilement pendant la stabilisation, et exige toujours un bouton visible, non masqué et activé par un véritable toucher Android. Le contrôle navigateur du panneau déplié et de son bouton de comparaison réussit.
- Régression native générale et documents sur l’APK signé exact (SHA-256 ci-dessous) : réussis sur Android 14 et 16, https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/51001943731. Aucun changement de binaire pour cet ajustement du test.

## Livrables

| Fichier | SHA-256 |
| --- | --- |
| ImmOptima-Test-v81.apk | `ebf892428586a22904aeb62ded64dcc4c32d9926150a169c1dbb34b83c820226` |
| ImmOptima-Client-Beta-v82.apk | `7893540e59287b8db01f662457cd0875775f6e982af3ee9fea8b6a4f8c831b30` |
| ImmOptima-Beta-Google-Play-v82.aab | `7da7ef93b1bfad764e3458ad541132741763da28c70521fe88456d1024b14dfc` |

La référence V24 reste conservée. Aucun téléversement dans Google Play ni changement de service de production n’est réalisé.
