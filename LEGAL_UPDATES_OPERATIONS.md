# Mises à jour juridiques — préparation du 27 décembre 2026

## État réel

Le code client et le catalogue embarqué sont inclus dans l’APK V87 et la bêta V88, générés le 27 décembre 2026 après le feu vert de l’utilisateur. Le service Firebase est préparé mais aucune fonction n’a été déployée et aucune tâche Cloud Scheduler n’a été activée : les accès de déploiement ne sont pas connectés à cette session. Le catalogue automatique des modèles ne sera actif qu’après déploiement du service et publication du premier catalogue revu. La rubrique client « Veille juridique » fonctionne séparément dans Actualités & conseils avec les flux publics existants et la sélection sourcée ; elle n’exige pas ce nouveau service. Les livrables V85 / V86 restent inchangés. Voir INTEGRATION_V87_V88.md pour les vérifications et livrables de cette génération.

## Fonctionnement

- L’application récupère le catalogue public une fois par jour à l’ouverture/reprise et au retour de connexion, sans envoyer les données du patrimoine, l’identité du bailleur ou du locataire. En cas d’échec, elle conserve sa dernière version et ne transforme jamais une tentative de récupération en date de revue juridique.
- Les modèles sont datés, numérotés et accompagnés de sources officielles. La date d’entrée en application, la durée de validité de la revue, le retrait d’un modèle et la compatibilité avec le moteur sont contrôlés.
- Un catalogue contient des données textuelles, jamais du code exécutable. Les versions revues peuvent actualiser les blocs des relances/mises en demeure et les clauses des nouveaux projets de bail sans nouvel APK. Les autres trames reçoivent leurs notes juridiques versionnées ; les modifications de logique de calcul ou de structure non prises en charge imposent une version du moteur et sont signalées comme incompatibles.
- Chaque document nouvellement préparé conserve son édition juridique. Les copies conservées ne sont pas réécrites par le chargement d’un catalogue ultérieur. Une réimpression historique ne constitue pas un nouveau modèle à jour.
- La tâche serveur vérifie les sources publiques chaque jour à 06:00, heure de Paris. Elle compare le contenu visible principal et signale les changements ou échecs. Elle ne modifie pas les textes juridiques elle-même et n’accorde aucune validation automatique : toute source modifiée fait passer les modèles concernés à « revue requise ».
- Un modèle retiré ou nécessitant un moteur plus récent ne peut plus être utilisé pour un nouvel export. Un modèle à revoir reste identifié comme tel ; aucune conformité permanente n’est garantie par une simple collecte de pages.

## Activation lors de la mise en ligne du service

Depuis le dépôt, avec les accès de déploiement Firebase du projet déjà configurés et les dépendances installées :

```sh
firebase deploy --only functions:rental:legalCatalog,functions:rental:watchLegalSources --project immoptima-6af3b
```

Cette commande est documentée pour une activation ultérieure ; elle n’a pas été exécutée. Le projet doit autoriser Cloud Scheduler et la fonction planifiée. Vérifier ensuite les fonctions et la tâche associée dans la console Firebase/Cloud Scheduler. Le catalogue public reste indisponible tant qu’aucun catalogue n’est publié.

Après la première veille, examiner `legalCatalog/watch` côté administration : `checkedAt`, `changed`, `failures` et `fingerprints`. La veille initiale marque tous les modèles comme à revoir ; elle ne se présente pas comme une revue du droit. Les pages de référence ne constituent pas une veille exhaustive de toutes les publications législatives.

Préparer un fichier privé de publication contenant `catalog` et `approvedFingerprints`. La partie `catalog` doit respecter le schéma de `legal-catalog.json`. Mettre à jour les textes et la date d’effet après revue juridique, augmenter la révision du catalogue et la version de chaque modèle modifié. Les empreintes approuvées doivent être exactement celles de la veille récente. Ne mettre dans le catalogue aucune donnée personnelle ni note interne.

```sh
node scripts/publish-legal-catalog.cjs --confirm-reviewed /chemin/prive/catalogue-revu.json
```

Le script exige des identifiants d’administration Firebase fournis par l’environnement, une veille de moins de sept jours, des empreintes approuvées et des versions croissantes. Il ne traite aucun courrier client, n’envoie aucun message et ne publie aucun APK.

## Sources de conception consultées

- Charges, provisions, régularisation et justificatifs : https://www.service-public.gouv.fr/particuliers/vosdroits/F947
- Relance puis mise en demeure pour loyers et charges : https://www.service-public.gouv.fr/particuliers/vosdroits/F31272
- Explications ANIL : https://www.anil.org/votre-besoin/louer/type-de-location/location-vide/charges/
- Documentation des tâches planifiées : https://firebase.google.com/docs/functions/schedule-functions
- Catalogue public HTTP : https://firebase.google.com/docs/functions/http-events

Les anciennes trames embarquées restent marquées « revue requise » ; la date de récupération d’un catalogue ne remplace jamais leur date de revue. Les deux nouveaux courriers sont référencés au 27 décembre 2026, sans prétendre à une certification juridique personnalisée.

## Vérifications

`tests/charge-recovery.cjs`, `functions/test/legal-updates.test.cjs` et `tests/rental-client-tools-ui.cjs` couvrent les calculs en centimes, les paiements partiels, les forfaits, les dates, les justifications, les liens vers les champs manquants, la signature, le PDF A4, l’archivage, la récupération d’un catalogue revu, les correctifs de clauses, la conservation de l’historique, les sources non autorisées et le repli hors ligne. Les tests de parcours de première utilisation, des quittances, des états des lieux et des documents bancaires restent couverts séparément.
