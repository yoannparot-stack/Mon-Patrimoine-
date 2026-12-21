# ImmOptima V79 / bêta V80 — actualités et pilotage locatif

Sources de compilation : e947238722fe509c2df141f3bc3de4aa1c4b208b.
Exécution : https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/50758699802.

## Contenu

- Actualités et conseils depuis le Dashboard et Plus, sources officielles, sélection ANIL/ADIL/Insee et vidéos de professionnels ; dates originales, vérification à l’ouverture quotidienne ou hebdomadaire, cache hors connexion et flux natifs Android.
- Suivi mensuel unifié, confirmations groupées de versements réellement reçus, journal de dettes existant, vérifications et accès aux quittances.
- Échéances ponctuelles ou récurrentes, notifications locales facultatives propres à l’appareil, permission Android explicite, contenu privé, ouverture du suivi et annulation.
- Projection de trésorerie sur 6/12 mois, hypothèses datées, dépenses ponctuelles/récurrentes et vacance, exclusion des soldes inconnus et prévention des doubles comptes.
- Dossier de justificatifs, fichiers PDF/photos locaux séparés par compte, export/réimportation du dossier, journal de dépenses réelles et CSV annuel des flux renseignés.
- Compatibilité des menus et conservation du thread Android pour le clic sur notification, sans accès WebView depuis le thread de la passerelle.

Les pièces binaires restent locales et se transfèrent avec l’export du dossier complet ; l’index est dans la sauvegarde/synchronisation du patrimoine. L’activation des notifications est locale et soumise au choix Android ; horaires approximatifs selon les réglages système. La trésorerie est un scénario, et le bilan des flux saisis n’est pas un résultat fiscal.

## Validation

- Compilation Java debug/release et signatures persistantes réussies. Certificat SHA-256 : `fed154b7a4201230dabe6c08d1365d471d62464dbbc596ca37c383479cbbee35`.
- Contrôles fonctionnels navigateur, scénarios métier et isolation Firestore réussis dans la compilation citée.
- Vérification des APK/AAB préparés et comparaison des actifs aux sources réussies. Bêta non débogable, achats désactivés et sans contournement personnel.
- Installation et démarrage réels de la bêta V80 réussis sur Android 14 et 16.
- Vérification native du même APK dans https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/50764417162 : Android 14 et 16 réussis pour le pilotage, les permissions réellement refusées puis accordées, l’affichage privé du rappel et son ouverture, la désactivation, le PDF binaire enregistré et relu, le dossier JSON complet avec pièces, l’isolation des comptes, la navigation et la persistance.
- Quittance et régularisation réellement enregistrées via le service d’impression Android et relues ; quatre états des lieux (entrée/sortie, nu/meublé) enregistrés avec les deux signatures et contrôlés sur Android 14 et 16.
- Au moins un flux public d’actualités récupéré pendant le contrôle Android 14 (`newsLiveSourcesAvailable: true`). Les indisponibilités partielles conservent le cache et restent affichées.
- Android 16 : installation bêta et parcours complet de V79 validés dans les exécutions citées.
- Référence du script de contrôle natif : `qa-pilot-v79.cjs` au commit `403b014c2c1c06f6f3b963486616c9d938fbccfd`, conservé au commit `add88094802cea639289cab91f90660a4a0d00ed`. Le contrôle des pixels et des gestes figure dans la régression Android complète.


Aucun achat activé, aucun téléversement dans Google Play ni changement de services de production.

## Livrables signés

| Fichier | SHA-256 |
| --- | --- |
| ImmOptima-Test-v79.apk | `7944354294aa978168c17621318fb38d37483e22b791df8802703f5bc522ee7b` |
| ImmOptima-Client-Beta-v80.apk | `5b924e8dd3efbe9b8ce12502cf8bc3e1fdc6538fa82b50dfa02209c888dbba64` |
| ImmOptima-Beta-Google-Play-v80.aab | `f8b4fc16abdc265cc474a8900b8b00fa71ca463212d85c32a964040bfb49baae` |

