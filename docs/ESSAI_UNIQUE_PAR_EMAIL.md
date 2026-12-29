# Un seul essai par adresse vérifiée — préparation du 29 décembre 2026

État : code préparé, aucun déploiement, facturation ou APK généré. L’ancien APK et les services en ligne ne sont pas modifiés par ces sources.

## Comportement

Le serveur vérifie le jeton Google/Firebase et son adresse email vérifiée. Le premier démarrage fixe une date serveur immuable. Un identifiant pseudonyme dérivé de cette adresse avec une clé secrète côté serveur relie les futurs comptes à cette date, même après réinstallation ou suppression/recréation du compte. Aucun email fourni par le client n’est utilisé. La migration reprend la date antérieure du compte connu. Une transaction arbitre les créations concurrentes. L’accès expire à 90 jours, sans achat automatique.

Le registre séparé contient seulement la date de début, une échéance de conservation et une version de notice. Il ne contient pas le dossier patrimonial, l’email en clair ou l’UID. C’est une donnée personnelle pseudonymisée, pas une donnée anonyme. Une autre adresse vérifiée reste une autre identité ; aucune promesse de contrôle « une personne physique » n’est faite. Les comptes déjà supprimés avant mise en place ne peuvent pas être reconstitués si leur historique a disparu.

## Conditions avant activation

1. Fixer et justifier une durée de conservation après expiration de l’essai, définir le traitement des oppositions et informer les clients de cette conservation minimale après suppression. Une durée finie implique une limite temporelle à la protection. Le titulaire a retenu douze mois après expiration des 90 jours ; la mise en œuvre et l’information restent à finaliser avant activation. Le code de préparation exprime les durées en jours : 365 jours correspondent à une année conventionnelle et doivent être présentés précisément si ce réglage est retenu plutôt que douze mois calendaires.
2. Configurer `TRIAL_IDENTITY_KEY` dans Secret Manager, valeur aléatoire forte, jamais dans l’application, Git ou les journaux. Préserver la clé : une rotation sans migration détruit la continuité d’identification.
3. Établir le coût et activer Blaze uniquement après accord. Cloud Functions exige ce plan ; un domaine personnalisé ne change rien à cette exigence.
4. Déployer l’endpoint de manière contrôlée avec `trialService/config` absent ou désactivé. Les requêtes échouent sans accorder de nouveau droit tant que la configuration n’est pas prête.
5. Tester en environnement isolé les règles, les transactions concurrentes réelles, les anciens essais, la suppression complète d’un compte, la recréation avec même email et l’APK sur téléphone. Les tests unitaires ne remplacent pas ces contrôles.
6. Après validation de la notice, configurer `enabled`, `privacyVersion` et `retentionDays` (jours après les 90 jours d’essai). Organiser et vérifier la suppression effective à `retainUntil`, y compris les sauvegardes. Une simple date Firestore ne réalise pas l’effacement.
7. Coordonner la nouvelle version Android et les règles serveur : les anciennes versions qui créent directement `rentalTrials` seront refusées par les nouvelles règles. Prévoir une mise à jour obligatoire ou un plan de transition validé avant publication de ces règles. Ne pas déployer les règles isolément sur les utilisateurs existants.

La suppression du compte efface toujours les données du compte et son authentification. Le marqueur minimal séparé est une exception à expliquer et justifier, pas un moyen de conserver le profil. L’audit par UID ne certifie pas l’absence de ce marqueur.

## Vérification effectuée

Les tests unitaires couvrent la date immuable, la migration UID, les mêmes emails avec casse/espaces différents, les comptes concurrents dans une simulation transactionnelle, l’expiration, le refus d’identités non vérifiées et des requêtes contenant un email ou une date forgés, la configuration absente et le verrou de suppression. La compilation Android complète et les essais sur services réellement déployés restent à faire lors de la prochaine préparation autorisée.

Validation locale : 42 tests Functions réussis, contrôle de rappel d’essai et contrôle des accès réussis, 6 tests d’audit de suppression réussis, génération/idempotence du patch natif réussies. Les règles Firestore ont été exécutées avec succès dans l’émulateur : écritures directes des essais refusées, marqueurs/configuration non accessibles aux clients, ancien essai non lié refusé, essai lié actif accepté, expiration/date future refusées. Aucune compilation Android, activation ou opération sur les données de production effectuée.
