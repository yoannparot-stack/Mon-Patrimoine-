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
