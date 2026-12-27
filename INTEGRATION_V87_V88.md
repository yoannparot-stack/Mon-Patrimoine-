# ImmOptima V87 / bêta V88 — 27 décembre 2026

Génération autorisée explicitement après intégration de la veille juridique et du lot locatif en attente. Aucun téléversement sur Google Play ni déploiement Firebase n’a été effectué.

## Contenu

- Veille juridique dans Actualités & conseils : filtre Juridique, brèves sourcées, publics concernés, date d’application explicite, actions à envisager, dates originales distinctes, marquage comme lu et compteur discret sur le dashboard.
- Relance amiable et mise en demeure pour charges, décomptes exacts, dates et justificatifs, signature, copies conservées et export PDF/texte ; aucun envoi automatique.
- Harmonisation visuelle des loyers/quittances, du dossier logement et des outils bailleur ; liens vers les champs manquants avec ouverture des rubriques et focus.
- Catalogue juridique versionné préparé côté client et serveur, édition conservée avec les documents historiques. **Le service automatique des modèles reste non déployé** : accès Firebase non connecté et premier catalogue revu non publié. La veille d’information du fil utilise séparément les flux publics existants.
- Les corrections déjà livrées en V85/V86 (dashboard, navigation Pilotage/Plus, quittance A4, récupération des copies et guidage des états des lieux) restent incluses.

## Provenance

Source de compilation : `ac62e220cc1e3d881625546ba08583649975ef74`, branche `personal/immoptima-access-v25`.

Workflow : https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/52092406336

| Fichier | Octets | SHA-256 |
|---|---:|---|
| ImmOptima-Test-v87.apk | 8260089 | 5b856d8bf1275b149bc8af41c589fd970c773978e5f61e2fe502f6f764edf280 |
| ImmOptima-Client-Beta-v88.apk | 6735662 | 41a9dc1ca568a61bf6d9fb21b2f1f6240e5768eafef37a1ef9a52b029eea22be |
| ImmOptima-Beta-Google-Play-v88.aab | 6632024 | 4aa7d7b9ee49660fc798976af4fa4104410d4c6b7091ad62064d38a051ed9bac |

Les 38 sources applicatives personnelles sont identiques octet pour octet à celles du dépôt. Les 41 assets de la bêta APK et AAB correspondent au manifeste de préparation. Signature persistante : `fed154b7a4201230dabe6c08d1365d471d62464dbbc596ca37c383479cbbee35`. Bêta release non débogable, achats désactivés et aucun accès personnel forcé.

## Vérifications

Les suites unitaires, navigateur et d’isolation des comptes ont réussi. Les tests Android installent les artefacts exacts sur API 34 et 36. Les parcours complets Android et les vérifications de la bêta ont réussi sur les deux API, avec enregistrement PDF natif. Le pilotage API 34 a réussi. Le premier passage du pilotage API 36 a été interrompu par un ANR du lanceur système Quickstep recouvrant le bouton de permission ; la relance ciblée sur le même artefact a réussi (job 161079234974). Tous les contrôles du workflow sont validés. Les captures et XML établissent cette cause sans modification des sources applicatives.

L’installation réelle par Google Play et l’authentification avec un compte Google de test réel ne sont pas couvertes ; aucun achat n’est activé dans cette bêta.

## Livrables conservés

- ImmOptima-Test-v87.apk : `libfile_d65e5a0e8c008191acded24f47be7c96`, version 0.
- ImmOptima-Client-Beta-v88.apk : `libfile_bf89ac1397a881919c779a17bf98f891`, version 0.
- ImmOptima-Beta-Google-Play-v88.aab : `libfile_7b35625cf06c81918301de8b90159653`, version 0.
