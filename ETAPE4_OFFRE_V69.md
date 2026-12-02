# Étape 4 — Offre et textes commerciaux

Candidate personnelle V69 / bêta client V70, préparées le 2 décembre 2026 à partir de la stabilisation V67/V68.

| Formule | Accès annoncé et vérifié |
| --- | --- |
| Découverte | Bilan et analyses d’un bien selon les données saisies ; découverte des encaissements et quittances sur un mois. Export JSON et récapitulatif annuel des saisies pour un bien accessibles sans Premium. |
| Essai | Suivi Premium pour un seul bien pendant 90 jours, après connexion et activation volontaire confirmée. Aucun prélèvement ni abonnement automatique. |
| Premium | Suivi sur plusieurs mois, nouveaux avis, trames de bail, régularisations, échéances et multi-biens, sous réserve de droits actifs vérifiés. |
| Après expiration | Données conservées et exportables en JSON ; pour un bien, bilan, récapitulatifs et justificatifs locatifs enregistrés consultables. Le multi-biens nécessite un abonnement actif. |

Prix de présentation : 3,99 €/mois ou 39,99 €/an. Les achats restent désactivés dans cette bêta. Les prix futurs réellement proposés par Google Play sont affichés depuis sa réponse native et nécessitent une confirmation explicite.

## Modifications

Les textes partagés sont centralisés dans legal-content.js et repris dans l’offre, le compte, les messages d’expiration et les conditions. La première ouverture distingue la découverte de l’activation de l’essai. Le récapitulatif annuel n’est plus présenté comme exclusif au Premium. Un comparatif déroulant précise les limites de chaque formule sans modifier les règles d’accès.

La fiche Google Play est mise à jour en brouillon. Les champs administratifs manquants et les blocages de publication/achat sont conservés. Assistance exclusivement par immoptima12@gmail.com. Aucun déploiement public ni achat activé.

## Validation

Les tests de l’offre contrôlent les tailles mobiles 320/393/430 px, les tarifs de présentation, la lecture des conditions et l’absence d’achat à l’ouverture ou à la sélection. Le parcours locatif vérifie l’activation volontaire, la durée de l’essai, le mois découvert, le mois suivant bloqué après expiration, l’export annuel conservé et l’exclusion du multi-biens de l’essai. Les réponses natives sont simulées : ces contrôles ne certifient pas un achat réel Google Play.

## Traçabilité de livraison

- Sources compilées : `62f9f60191c62e60222907496419f03e5d96fc32`, branche `personal/immoptima-access-v25`.
- Exécution : https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/46919572925
- V69 APK personnel : SHA-256 `7c75208bc8e014400ea37d8f87c90054d873ba4a35ff4270d09704dab9bbf4b9` ; 25 fichiers applicatifs comparés aux sources.
- V70 APK client : SHA-256 `9a6113e77ea29b18cac2f119b57e35960b1be3a4963d6c244d34a50715001b5e` ; 28 fichiers vérifiés contre le manifeste préparé.
- V70 AAB : SHA-256 `ca2c285b18886d7b9ce6968eb136b8dc5370d9cd34b441bf4a9673ec52aa8b31` ; mêmes ressources client, achats désactivés.
- Les trois livrables ont reçu une confirmation de sauvegarde avec identité et métadonnées locales appliquées.

Les tests détaillés dans le navigateur utilisent des comptes fictifs et des réponses natives simulées. Les contrôles Android de la bêta client portent sur l’installation et le lancement, pas sur un achat ou une connexion Google réelle. Les tests Android détaillés portent sur l’APK personnel.

## Résultat final

Les six tâches de validation sont en succès : compilation et suites de navigateur, sécurité des règles cloud, parcours personnel détaillé Android API 34 et 36, installation et lancement client API 34 et 36. Le premier passage personnel API 36 a rencontré une fenêtre système « Quickstep isn't responding » ; la capture a été examinée et le même contrôle a réussi sur un émulateur neuf, sans changement des sources ni du binaire. Les suites de stabilisation sont conservées sur les deux variantes.

Étape 4 clôturée pour les textes et leur intégration dans les candidates testées. La publication et la facturation ne sont pas engagées ; les informations administratives et les procédures signalées dans publication-readiness.json restent à finaliser.
