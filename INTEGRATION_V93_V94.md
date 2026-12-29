# ImmOptima V93 personnelle / V94 bêta — préparation du 29 décembre 2026

Feu vert explicite : générer le dernier APK personnel et la bêta. Aucun dépôt Google Play, déploiement Firebase ou achat fournisseur n’est demandé.

Cette génération reprend V91/V92, les sélections des motifs de relances et les documents associés, ainsi que l’adaptation native au contrôle d’essai unique par adresse Google vérifiée. Le serveur de contrôle n’est pas encore déployé : la bêta ne doit pas annoncer un essai activé si cette vérification est indisponible. Les fonctions locales gratuites restent disponibles, l’accès personnel conserve son déblocage de test. Paiements et suppression serveur restent désactivés.

Les choix commerciaux validés (accroche 1, version visuelle 2 et photos B) concernent la fiche Google Play et ne constituent pas une publication. Les pages légales restent préparatoires. CM2C est différé jusqu’à la dernière étape avant commercialisation. Le titulaire accepte les recommandations de suivi du coût Blaze, sans activation effectuée. La durée retenue pour le registre minimal anti-abus est de douze mois après la fin des 90 jours, à documenter et paramétrer avant activation, avec effacement effectif contrôlé ; une durée finie limite la protection après suppression du compte et de ce marqueur.

Les numéros de version sont incrémentés pour permettre une mise à jour des APK déjà distribués. Les contrôles et les empreintes des fichiers livrés seront ajoutés après construction.

Contrôles préalables supplémentaires : isolation de la comparaison avant/après du test de sauvegarde défaillante pour exclure une réponse marché indépendante ; resserrement des espacements des paragraphes des courriers locatifs dans le PDF afin que les références de la mise en demeure courte ne débordent pas seules sur une deuxième page. Aucun texte retiré ni taille de police réduite. Test PDF court sur une page, conservation de la signature et de l’archive, documents longs et annexes paginés : réussis localement.

## Livraison validée

Les huit tâches du workflow ont réussi : construction, règles Firestore, installation de la bêta release, parcours Android et pilotage sur API 34 et 36. Exécution de référence : https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/52622540300 ; source construite `8b347fb1dc7bde435db06d92170a0705da5b1ca3`. Les modifications suivantes de la préparation concernent uniquement l’isolation du cache marché du test de navigation et un commentaire de workflow ; tous les fichiers applicatifs embarqués restent identiques aux sources courantes, vérifiés après téléchargement.

Fichiers sauvegardés :
- `ImmOptima-Test-v93.apk` : 9 465 172 octets ; SHA-256 `6cb6ac58a3cff34c5a4677d43e52fc56724096dceb7e2a9129037e5f837a015d`.
- `ImmOptima-Client-Beta-v94.apk` : 7 838 345 octets ; SHA-256 `fb52065d72bba93fe728e7547e8a0bf7abed0fbbc8a84fb3784fa1ccc0352ffc`.

Le certificat de signature est identique à celui des versions précédentes. Les 53 ressources de la bêta ont été comparées au manifeste indépendant préparé à partir des sources courantes. Les tests sont réalisés sur émulateurs et données fictives ; ils ne garantissent pas l’absence de tout défaut sur chaque téléphone. Aucun paiement, courriel réel, déploiement Firebase ou dépôt Google Play effectué. Le contrôle d’essai côté serveur attend son activation ; l’APK personnel conserve son déblocage pour les essais.
