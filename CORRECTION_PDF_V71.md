# Correction prioritaire PDF locatif — V71 personnelle / V72 client

6 décembre 2026. Le PDF fourni par le titulaire est bien un fichier PDF, mais contient le formulaire actif de gestion locative et du contenu de synthèse bancaire au lieu de la pièce attendue. Aucune copie ni donnée du document privé n’est ajoutée au dépôt.

## Correction

L’export Android des quittances, reçus partiels, avis et régularisations utilise désormais un instantané HTML autonome issu du document validé. Ce HTML comprend uniquement la pièce locative, ses styles, ses dates et sa signature éventuelle. Il ne contient pas la page de l’application, les formulaires, la navigation ou les styles du dossier bancaire.

La méthode native `printRentalDocumentHtml` charge cet instantané dans un WebView séparé, attend sa fin de chargement, puis crée une tâche d’impression A4 portrait. Le WebView de l’application n’est plus l’objet imprimé pour ces pièces. Le WebView d’impression n’a ni JavaScript, ni interface AndroidBridge, ni accès fichier/contenu, et bloque le réseau. Il reste référencé jusqu’à la fin de la tâche puis est détruit. Les doubles demandes simultanées sont refusées. Le nom proposé distingue le type de pièce et sa période.

L’application indique que le document est transmis au sélecteur d’impression ; elle ne prétend pas qu’un fichier a été enregistré avant sa confirmation dans Android. Les règles d’accès restent vérifiées et un changement de pièce pendant cette vérification exige une nouvelle demande. Aucun paiement, montant ou locataire n’est modifié par l’export.

## Validation préparatoire

Le nouveau scénario reproduit la présence d’un ancien dossier bancaire et d’un formulaire ouvert. Il vérifie que le HTML envoyé à Android les exclut, puis déclenche un `afterprint` qui vide le conteneur de l’application : l’instantané reste indépendant. Les vrais PDF de cinq cas sont relus par extraction de texte : quittance, reçu partiel, avis, régularisation et quittance avec avis et signature. Les périodes complètes, montants et identités fictives sont contrôlés, ainsi que l’absence de contenu bancaire/formulaire et la conservation des paiements. Ces contrôles passent sur les variantes personnelle et client préparée.

La régression de documents existante passe également : dates complètes, départ anticipé, signature et régularisation. Une échéance de test fixée au 5 décembre, devenue passée, est déplacée au 31 décembre pour conserver le scénario futur sans changer la règle applicative.

La recette Android est renforcée : les deux types de pièces sont enregistrés via le véritable sélecteur système, le fichier écrit sur l’émulateur est récupéré, ouvert et son texte contrôlé. Un aperçu affiché ou un simple appel de méthode native ne suffit plus comme preuve. Résultats finaux et empreintes de livraison à consigner après compilation.

## Références techniques

- https://developer.android.com/training/printing/html-docs
- https://developer.android.com/reference/android/webkit/WebView#createPrintDocumentAdapter(java.lang.String)

Les maquettes commerciales restent à revoir séparément. La génération demandée intègre les sources existantes, dont le guide client de l’étape 5. Aucun achat ni service de production supplémentaire n’est activé.

## Date d’établissement demandée pendant la correction

Le champ « Date d’établissement » est maintenant modifiable dans la préparation du document, avec la date du jour proposée pour une nouvelle pièce. Appliquer une autre date ne modifie ni le mois/période ni les mouvements d’encaissement. Une date invalide est refusée et toute signature est retirée si la date change, afin de signer le document réellement exporté. Les copies volontairement conservées reprennent cette date. La date personnalisée est vérifiée dans le PDF final navigateur et dans la recette Android native.

Un contrôle de mise en page a révélé une assertion exécutée avant la fin des deux frames de rendu sur la machine de compilation. L’attente fixe de 100 ms du test est remplacée par une attente des frames ; les assertions de géométrie restent identiques. Aucun assouplissement de l’objectif d’affichage sur un écran.

## Livraison et preuve Android finales

- Sources compilées : `e3a6716f9d6aa0304068b4220a881561e75045bb`.
- Compilation et tests navigateur/cloud : exécution `47652107438`, deuxième tentative. La première tentative avait rencontré des réponses HTTP 429 de Maven Central ; la reprise des mêmes sources a compilé les fichiers signés.
- Vérification finale dédiée du même APK, sans recompilation : https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/47654495920 — Android API 34 et API 36 en succès. Le workflow vérifie l’empreinte de l’APK avant installation.
- Quittance et régularisation réellement enregistrées via le sélecteur système, puis récupérées et ouvertes depuis le stockage. Dates d’établissement personnalisées, périodes complètes, montants, absence de contenu bancaire/formulaire, une page et encaissements inchangés contrôlés.
- Les premières tentatives d’automatisation ne sélectionnaient pas la destination PDF, lisaient le fichier avant la fin d’écriture ou interprétaient les espaces du chemin via ADB. Ces erreurs de contrôle ont été corrigées. Le dialogue connu du lanceur Quickstep de l’émulateur est traité sans ignorer une erreur de l’application.
- Les tests Android généraux initiaux avaient été interrompus par ces erreurs de contrôle ; ils ne sont pas déclarés intégralement réussis. Les suites navigateur complètes et la recette native ciblée finale sont réussies. Les APK client se sont installées et ont démarré sur les deux API ; leurs essais détaillés restent couverts dans le navigateur.

| Livrable | Octets | SHA-256 |
| --- | ---: | --- |
| ImmOptima-Test-v71.apk | 8046166 | 5838132ec74c935d805988e2a3918a77d9926d0a030925ec7666533ecf38e063 |
| ImmOptima-Client-Beta-v72.apk | 6534027 | f6306c507180b494f3e2435e1d9ecd615398ed438b9ee7c7ebbc57939a8e37e3 |
| ImmOptima-Beta-Google-Play-v72.aab | 6432682 | 77e1e48d211578e923fbd2fed0f81f8f0da1baa9d7d115a37d9ccf3d190911c9 |

Les 25 fichiers applicatifs personnels et les 28 fichiers/configurations client correspondent aux sources préparées. La signature persistante reste `FED154B7A4201230DABE6C08D1365D471D62464DBBC596CA37C383479CBBEE35`. Les trois fichiers ont reçu une confirmation de sauvegarde avec identités et métadonnées locales vérifiées. Le téléphone principal doit recevoir V71 personnelle en mise à jour, après export JSON et sans désinstallation. Aucune publication Play ni ouverture des achats engagée.
