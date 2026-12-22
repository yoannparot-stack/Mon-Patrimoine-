# ImmOptima V85 / bêta V86 — 22 décembre 2026

Lot généré sur feu vert explicite de l’utilisateur, depuis `fa901306414bf8bcc8b071afde66435d6103bad6`, exécution de compilation `51163858221`. Aucun envoi à Google Play.

## Contenu

- Dashboard : hauteur calculée selon les cartes et les barres fixes ; défilement sans recouvrement sur petits écrans.
- Navigation : Pilotage locatif dans la barre basse ; Optimisation dans Plus ; sections outils, aide/compte et sauvegardes regroupées.
- Suivi locatif : présentation structurée, onglets alignés, informations secondaires repliables et absence de confirmation groupée sans versement sélectionnable.
- PDF locatifs : quittance, avis suivant et signature sur un A4 pour le cas court avec excédent ; les contenus longs restent paginés sans masquage.
- Quittances conservées : instantané lors de l’export PDF, réouverture depuis historique/suivi/dossier avec date, avis et signature préservés, pas de nouveau paiement, pas de doublon pour un export identique. Un PDF jamais conservé antérieurement ne peut pas être retrouvé rétroactivement.
- État des lieux : liste cliquable des champs manquants, ouverture des rubriques et sous-rubriques, défilement et focus sur le champ ; mise à jour des repères pendant la correction, sans compléter les valeurs ni modifier les copies enregistrées.

## Fichiers vérifiés

| Livrable | Taille | SHA-256 |
| --- | ---: | --- |
| ImmOptima-Test-v85.apk | 8 239 325 octets | 48cbb43dc2ecebdf3223ee3714564d2feaf022231b69f87b26d145cca1e2c002 |
| ImmOptima-Client-Beta-v86.apk | 6 714 898 octets | 0fbb7acff43c337e2117b601aa87d22df34d95215c01a76400db031d8324ebe3 |
| ImmOptima-Beta-Google-Play-v86.aab | 6 613 876 octets | bbb3ce35da87fdd97572b574353d339ca0cc330381e55ff311680aeb6974614c |

Certificat persistant vérifié : `fed154b7a4201230dabe6c08d1365d471d62464dbbc596ca37c383479cbbee35`. Les principaux fichiers de l’APK personnel correspondent octet pour octet au dépôt ; les 37 fichiers de la bêta correspondent au manifeste de préparation, dans l’APK et l’AAB. La bêta reste sans contournement personnel, sans achats activés et non publiée.

## Validation

Compilation et signature réussies ; suites navigateur de la version personnelle et de la bêta, contrôles des règles cloud et contrôles des fichiers compilés réussis. Régressions ciblées : `tests/inspection-help-ui.cjs`, `tests/rental-retrieval-ui.cjs`, `tests/dashboard-clearance-ui.cjs`, `tests/plus-navigation-ui.cjs`.

Installation/lancement de la bêta et pilotage natif réussis sur API 34 et 36. La première assertion Android sur l’export comparait tout le patrimoine, alors que l’export conserve désormais une copie : elle est corrigée pour vérifier les encaissements inchangés et la copie récupérable. Le contrôle complémentaire `51165371896` utilise l’APK V85 exact, avec empreinte imposée et contrôle des sources embarquées.

Vérification complémentaire terminée avec succès sur les API 34 et 36 : interface réelle, enregistrement et relecture des PDF de quittance et de régularisation, ainsi que les quatre trames d’état des lieux. Aucune reconstruction des APK après ces essais.
