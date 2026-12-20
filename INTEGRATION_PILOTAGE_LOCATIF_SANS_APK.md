# Pilotage locatif — intégration des quatre priorités, sans APK

Périmètre demandé : compléter le suivi mensuel, les rappels, la trésorerie et le dossier documentaire/financier. Les actualités restent intégrées. Aucun APK, AAB ni nouvelle bêta n’a été généré ; aucun déploiement, envoi au locataire ou changement de tarif/service de production. Les enregistrements GitHub portent tous `[skip ci]`.

## 1. Suivi mensuel unifié

Le bouton existant « Ce mois-ci » ouvre désormais le même espace que « Pilotage locatif » dans Plus ou l’accès du dossier du bien. Six vues : mois, échéances, trésorerie, dossier, dépenses et année. Périmètre tous biens ou un bien ; période sélectionnable.

- Les états du journal existant sont réutilisés ; un mois absent n’est jamais déclaré impayé.
- Versements groupés : sélection individuelle, montant et date réellement reçus, confirmation par versement puis récapitulatif de l’affectation avant sauvegarde. Aucun montant ne vaut confirmation automatique.
- Le moteur existant affecte aux dettes antérieures du même locataire avant la période choisie. Les mois partiels, changements de locataire et périodes déjà renseignées passent par le journal détaillé. Aucun doublon ajouté par l’outil groupé.
- Écriture atomique du groupe, contrôle du compte, de la version des données et du formulaire pendant les autorisations asynchrones ; restauration du groupe en cas d’échec de sauvegarde.
- Un point peut être marqué vérifié, sans prétendre qu’il est payé. Le marqueur est invalidé si les données du paiement changent. Les liens vers le journal et les quittances existantes sont conservés.

## 2. Échéances et notifications

Les rappels existants sont conservés dans le même journal. Ajout du délai de rappel (jour même, veille, semaine précédente), de la répétition mensuelle/annuelle et de la dernière validation. La répétition prépare la prochaine date après confirmation de l’utilisateur ; elle ne déclare pas les autres périodes réalisées.

Activation facultative, propre à l’appareil et au compte, hors synchronisation du patrimoine. Source Android préparée : permission POST_NOTIFICATIONS demandée depuis le bouton d’activation, alarme locale approximative, regroupement des rappels dus, notification générique sans nom de locataire/adresse/montant, ouverture des échéances, annulation en cas de désactivation, changement de compte, suppression ou validation. Réarmement après redémarrage de l’appareil. Aucun réveil exact ni permission d’alarme exacte.

Le système Android peut différer un rappel selon ses réglages d’énergie ; une heure précise n’est pas garantie. Les restrictions d’accès au portefeuille et les divergences de compte de synchronisation empêchent la reprogrammation sous un autre compte. Limites : 50 échéances par bien, 500 dans la programmation native.

Références : https://developer.android.com/develop/ui/views/notifications/notification-permission ; https://developer.android.com/develop/background-work/services/alarms.

## 3. Trésorerie prévisionnelle

Projection de 6 ou 12 mois, à partir du mois suivant, par bien ou consolidée, avant impôts. Cartes mensuelles sur téléphone et tableau sur grand écran ; recettes, sorties, solde et trésorerie cumulée distincts.

- Trésorerie affectée au début du scénario, datée au mois de départ ; elle est à reconfirmer au changement de mois et ne représente pas une connexion bancaire.
- Loyers et provisions attendus, mensualités de crédit déclarées ou calculables, charges bailleur, PNO, autres frais et taxe foncière. Décaissements récupérables renseignés séparément : les provisions reçues ne sont pas assimilées à du revenu disponible.
- Mois sans loyer déclarés par le propriétaire ; crédits et dépenses continuent. L’occupation renseignée et les dates de crédit restent des hypothèses, pas des encaissements observés.
- Taxe foncière au mois choisi ou provision mensuelle explicitement signalée ; arrondi au centime. Fins de crédit calculées à partir de la durée signalées comme estimées.
- Dépenses prévues ponctuelles, mensuelles ou annuelles, date de fin facultative, recettes supplémentaires, distinction propriétaire/récupérable/dépôt. L’option de remplacement d’un poste de base évite le double compte, notamment pour la taxe foncière.
- Les données manquantes/invalides laissent le solde concerné et le cumul sans valeur calculée. Les montants connus restent visibles. Aucune réécriture des loyers, du bail, des crédits ou des séries historiques.

## 4. Dossier et récapitulatif financier

Index commun aux copies locatives conservées, états des lieux et bail, plus pièces PDF/JPEG/PNG ajoutées (5 Mo par pièce, 100 pièces par bien). Recherche par titre, bien, date, type, nom de fichier et dépense liée. Les documents générés s’ouvrent dans leurs outils existants, sans reconstruire ni modifier silencieusement le document signé.

Les dépenses réellement payées alimentent le journal existant. Une prévision peut être liée à son paiement réel une seule fois par occurrence ; elle reste distincte des chiffres historiques. Les dates futures ne sont pas enregistrées comme dépenses payées.

Récapitulatif annuel : mouvements réellement datés des encaissements, dépenses payées, différence des flux renseignés, pièces datées et CSV. Une ventilation d’un versement entre plusieurs périodes est additionnée à hauteur des flux réels ; les doublons incohérents sont exclus et signalés. La différence des flux saisis n’est pas présentée comme un résultat fiscal ni comme une trésorerie bancaire complète ; crédits non inscrits au journal et mois absents restent explicitement hors de ce total.

### Conservation des pièces

Les fichiers sont dans IndexedDB sur l’appareil, séparés par compte/bien/document, pour préserver la limite de taille du portefeuille synchronisé. La sauvegarde JSON ordinaire et le cloud incluent l’index, pas ces binaires. Une indication est ajoutée au dossier et aux choix de sauvegarde.

L’export complet du dossier comprend les fichiers, leur index, un instantané du bien et un récapitulatif financier. Réimportation des fichiers dans le même bien après restauration éventuelle du patrimoine, sans remplacer ses paiements ni ses finances par l’instantané. Maximum 20 Mo par export/import ; au-delà, les pièces peuvent être exportées individuellement. Les fichiers absents d’un autre appareil sont signalés. Une réimportation refusée ne modifie pas les fichiers ; une erreur de sauvegarde restaure les anciens binaires et métadonnées.

## Vérifications réalisées

- `tests/management-pilot.cjs` : affectation des versements, confirmations, absence de doublons et de mutations, revenus réels aux dates des mouvements, CSV, dépenses invalides exclues, vacance, charges inconnues, remplacement de taxe, dates des crédits, solde de départ périmé, notifications désactivées et récurrences aux fins de mois/années bissextiles.
- `tests/management-pilot-ui.cjs` : parcours complet dans le navigateur, versement groupé, annulation d’une sauvegarde défaillante, formulaire modifié pendant une autorisation, projection 6/12 mois, dépense réelle, PDF local séparé par compte, export/réimportation, refus d’autorisation, restauration du binaire après échec, CSV, permission simulée, rappels faits, Retour, rechargement et changement de compte.
- `tests/ui.cjs` complet et `tests/journey-ui.cjs` réussis : parcours existants, sauvegardes/imports, navigation et disposition mobile conservés.
- Modèles finance, document-design, solo-landlord et préparation client/bêta réussis. Les nouveaux scripts et tests sont ajoutés à la préparation des futures versions.
- `tests/management-native-patch.py` : insertion du code Android, réutilisation de la sauvegarde binaire, permissions, récepteur de redémarrage et alarme non exacte vérifiés sur une source de test. Aucune compilation Android exécutée.

## À vérifier lors de la prochaine génération autorisée

Compilation Java et installation réelle Android, acceptation/refus de notification, réception application fermée/redémarrage, navigation depuis notification, sélecteur PDF/photo et export/restauration de dossiers sur téléphone. Les tests navigateur utilisent une passerelle Android simulée et ne remplacent pas ces contrôles natifs. Aucun résultat Android n’est annoncé comme validé pour ces nouveautés avant ce passage.
