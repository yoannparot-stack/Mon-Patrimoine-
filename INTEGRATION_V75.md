# ImmOptima V75 — demandes du 7 décembre, intégration du 8 décembre 2026

Le feu vert porte sur la liste complète et la génération d’un APK personnel. Les données existantes et la V24 de référence sont conservées. Aucun achat réel, publication Play ou déploiement payant.

## Comportements livrés

- Première utilisation : identité et caractéristiques, loyer, valeur, dépenses et financement, puis dossier locatif et suivi des paiements. Le crédit saisi par mensualité ne bloque pas la préparation du dossier parce que le taux est inconnu.
- Crédit : choix explicite entre calcul par taux et mensualité totale assurance comprise. Suppression des champs assurance mensuelle fixe et note. Les anciennes informations sont conservées en données ; les mensualités connues héritées sont reconnues. Une simple modification de banque n’écrase pas la mensualité. Une modification explicite du taux d’assurance remplace l’ancien montant fixe. Les projections nécessitant un taux ne supposent pas un taux nul si le taux est inconnu.
- Documents locatifs : zone de signature cliquable et accessible au clavier ; quittance acquittée avec vert renforcé. Autres charges/taxes avec montant et motif obligatoires, inclus dans les totaux, reçus partiels, avis, journal et report de dette. Une taxe reste propre à sa période : elle n’est pas recopiée dans un nouveau mois. Pas de double compte des provisions ; vérifier les justificatifs. TEOM hors frais de gestion.
- Évolution du bien : les trois courbes restent ensemble. Le choix de période change réellement le domaine temporel de l’axe, même si l’acquisition est récente ; aucune observation n’est créée avant l’acquisition. Fenêtre et provenance restent explicites.
- Taux : observations par durée 15/20/25 ans et moyenne, source et période visibles, actualisation manuelle et vérification après sept jours à l’ouverture du simulateur. Lecteur Android HTTPS vers une source publique fixe, sans données client, sans cookies. Cache daté conservé et message explicite si le réseau ou le format de la publication est indisponible. Aucun taux bancaire personnel ni TAEG n’est annoncé.
- Banque : offre d’achat avec désignation, prix, date, validité et conditions de financement ; choix avec/sans prêt. Courrier d’accompagnement de demande de prêt depuis le simulateur, avec paramètres et accès à la synthèse bancaire. Aperçu, signature tactile, invalidation des signatures à l’édition, export Word OOXML modifiable avec image embarquée, et PDF natif isolé. Les deux courriers ne portent aucune marque ImmOptima. Aucun envoi automatique et aucune signature réutilisable conservée.
- Marché : « Fiabilité » remplace « Confiance ».
- Démonstration : retrait de la surface cliente et de la génération du portefeuille fictif. Aucun effacement automatique des données déjà présentes.

## Sources consultées

- Offre d’achat : https://www.service-public.gouv.fr/particuliers/vosdroits/F2753 (consultée le 08/12/2026). Aucun acompte au stade de l’offre ; validité et condition suspensive explicites ; vérification notariale conseillée dans l’interface.
- TEOM : https://www.impots.gouv.fr/particulier/questions/je-suis-locataire-mon-proprietaire-me-demande-de-payer-la-taxe-denlevement-des (consultée le 08/12/2026).
- Taux par durée : https://lobservatoire.creditlogement.fr/publications/analyse-marche-immobilier-novembre-2026/ (consultée le 08/12/2026). Repli initial : moyenne 3,66 %, 15 ans 3,44 %, 20 ans 3,69 %, 25 ans 3,72 % ; hors frais et assurance. La moyenne Banque de France toute durée est distincte et n’est pas transformée artificiellement en taux par durée.

## Vérifications

Tests purs de calculs locatifs, de report, d’amortissement, de profils et de dossiers ; parcours mobile général complet ; parcours spécifique nouvelle saisie, période des courbes et taxes ponctuelles ; signatures au doigt, export DOCX binaire et PDF isolé. Les deux Word ont été ouverts avec python-docx, les ZIP/relations/images vérifiés, puis rendus dans LibreOffice et inspectés visuellement. Les deux PDF ont été ouverts, relus et inspectés, sans marque. Exemple standard sur une page A4.

La compilation et les preuves de fichiers réellement enregistrés sur Android sont consignées ci-dessous après leur achèvement.

## Compilation finale

- Source de l’APK : `0998da0b6a2d068bd4bb937c7e51b382a9e9d3dd`.
- Build `48011197979`, deuxième tentative : compilation, tests JavaScript, navigateur et PDF, version client et audit de règles cloud réussis. Une première tentative a rencontré une assertion intermittente d’affichage de l’aide ; le parcours complet a été vérifié localement et est passé lors de la relance. Une compilation antérieure avait rencontré une limitation HTTP 429 sur Maven Central, sans changement des composants.
- APK personnel V75 : 8 062 690 octets ; SHA-256 `86be0dbbd992acc6e9952188dae8d505c2d108c65968d89bcdc6d374a956fa73`.
- Onze sources principales embarquées comparées octet par octet aux fichiers validés, dont les deux nouveaux modules, le parcours, les crédits et les documents locatifs.
- Certificat SHA-256 inchangé : `FED154B7A4201230DABE6C08D1365D471D62464DBBC596CA37C383479CBBEE35` ; installation prévue par-dessus V73, sans désinstallation.

## Documents et taux vérifiés sur Android

Run ciblé `48011295791`, job `147289601894`, artefact `16146507042`, Android API 34 : succès. Le même APK a été installé et son hash a été confirmé. Les deux courriers ont reçu une signature dessinée via les événements d’entrée de la WebView. Les boutons Word et PDF ont ouvert les sélecteurs Android ; quatre fichiers ont été réellement enregistrés, récupérés et rouverts. Les Word sont des ZIP OOXML valides avec image de signature embarquée ; les PDF contiennent le texte prévu et aucune marque ni formulaire ni rapport bancaire parasite. Les deux PDF ont été inspectés visuellement, une page A4 par exemple. Le portefeuille est resté inchangé.

Le lecteur de taux a également été exécuté depuis cet APK Android contre la source publique réelle : résultat sans erreur, publication Novembre 2026, 15 ans 3,44 %, 20 ans 3,69 %, 25 ans 3,72 %, moyenne 3,66 %, vérification datée du 08/12/2026. Le bouton ne transforme pas ces observations en taux contractuel.

Les tests Android généraux API 34/36 déclenchés automatiquement sont distincts de cette preuve ciblée ; aucun test avec le compte Google réel du client ni publication Play n’est annoncé.
