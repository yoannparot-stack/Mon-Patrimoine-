# ImmOptima — audit du parcours client V65 / V66

Reprise de la référence V63 personnelle / V64 client, le 1er décembre 2026. Vérifications avec des données fictives. L’évaluation décrit des parcours exécutés et une revue de sources, pas des retours de clients payants.

## Constats et corrections

| Constat client | Correction |
| --- | --- |
| Après un versement sur un ancien mois, le formulaire revenait au mois courant. Un deuxième versement pouvait être refusé pour incohérence de dates ou être affecté au mauvais mois après modification des dates. | Le mois sélectionné est conservé pendant la session du dossier, y compris après correction ou changement de locataire. Les périodes et montants déjà enregistrés sont repris pour un versement complémentaire ; son montant reste vide et sa confirmation décochée. Une nouvelle ouverture ou un changement de bien repart du mois courant. |
| Deux locataires successifs dans un mois étaient assimilés à des doublons. Le guidage pouvait redemander les encaissements sans fin. | Revue commune par mois et occupation, utilisée par le suivi mensuel et la prochaine étape. Deux occupations distinctes peuvent être renseignées ; une occupation absente reste à vérifier. Les doublons d’une même occupation restent refusés. Aucun montant payé par un locataire ne compense celui d’un autre et aucune quittance fusionnée n’est créée. |
| Pour un bien vacant ou personnel, les dépenses pouvaient disparaître du guidage alors qu’elles sont nécessaires au bilan. | Le guidage continue vers charges, taxe foncière, assurance et autres dépenses. Les loyers et le taux d’occupation restent exclus de ces parcours. |
| La confirmation d’un bien personnel présentait encore les étapes dossier locatif et paiements. | Les étapes affichées suivent la situation : loué, vacant, personnel ou à préciser. |
| Un DPE facultatif invalide était accepté lors de l’ajout. | Une valeur renseignée doit être comprise entre A et G ; une valeur inconnue peut rester vide. La saisie en minuscule est normalisée. |

| Une confirmation de quittance pouvait rester visible lors de l’ouverture rapide d’une régularisation ou d’une copie. | Le message temporaire est remplacé par le nom du document effectivement affiché : quittance, reçu, avis ou régularisation. |

## Recette réalisée avant compilation

- 28 suites de contrôles métier, calculs, imports, accès, documents, crédits, épargne, guidage et optimisation : réussies.
- 9 suites navigateur sur la candidate client sans déblocage personnel : réussies. Première ouverture, logement avant loyers, reprise de brouillon, paiement, versements fractionnés, correction, changement de locataire, historique, périodes, signatures, sauvegarde JSON réelle et restauration, refus d’accès, offre et absence d’achat automatique.
- PDF réellement générés et texte extrait : périodes complètes, départ anticipé, avis indépendant et régularisation des charges. Journal de paiements inchangé après les ajustements d’export.
- Formats mobiles 320, 393 et 430 px couverts dans les suites concernées. Captures relues : démarrage, étape suivante, documents et suivi.
- 30 tests métier/serveur et 6 tests de l’audit de suppression : réussis. Réponses serveur et identités fictives.
- Le blocage de publication reste effectif lorsque les prérequis sont absents.

Un scénario de test supposait implicitement que le mois courant était novembre. Il choisit maintenant explicitement décembre pour son avis ; l’échec lors du second versement a également révélé et permis de corriger le retour intempestif au mois courant.

## Limites de clôture

Cette recette valide les parcours locaux et les réponses distantes simulées. La compilation et les contrôles Android font l’objet de la chaîne de livraison. Les tests Android détaillés historiques couvrent la version personnelle ; les contrôles natifs de la bêta portent sur son installation et son démarrage. Les parcours détaillés client sont exécutés dans le navigateur mobile avec les fichiers effectivement préparés pour la bêta.

Restent à exécuter avec les services configurés : connexion Google réelle, essai serveur, sauvegarde et restauration entre deux appareils, suppression distante et achats/restauration d’abonnement dans le canal Play. Ces opérations ne sont pas déclarées réussies par cet audit. Les achats et la suppression distante automatique restent désactivés ; aucune publication ni activation de facturation cloud n’est engagée.

Assistance exclusivement par e-mail : immoptima12@gmail.com. Aucun téléphone ni adresse privée n’est ajouté aux écrans d’assistance.
