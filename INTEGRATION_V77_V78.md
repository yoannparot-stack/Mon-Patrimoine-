# ImmOptima V77 / bêta V78

Sources compilées : 3dd843615857742cfa4d28cf5afe0de1f67ffa53.
Exécution : https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/49486374629.

- États des lieux entrée/sortie, nu/meublé : pièces, compteurs, accès, photos, signatures, sauvegarde et PDF.
- État correct et vétuste ajoutés sans transformer les anciens états enregistrés. Commentaires facultatifs conservés ; application à toute une pièce avec confirmation et conservation des commentaires. Les conditions restent à constater.
- Comparaison de sortie avec l’entrée ; aucun état, index ou signature de sortie supposé.
- Courbes : les crédits saisis par mensualité sans taux ne masquent plus la synthèse. Seuls les montants de dette connus sont affichés, liaison déclarative identifiée. Aucun amortissement à taux fictif ; données historiques prioritaires.
- Choix de la période conservé au redimensionnement mobile. Premier point visible même sans historique.
- Très petit écran : règles du bandeau de reprise harmonisées avec le mode compact, contrôle complet 320 × 568 réussi.

Validation locale réussie : tests/ui.cjs complet, inspections-ui (quatre PDF et états/commentaires sauvegardés), inspections, graphs-observed, finance, document-design, refinements-v75, property-readiness, client-simplicity et client-preparation.

Compilation et signature réussies. Bêta installée et ouverte sur Android API 34 et 36 (sans test de compte Google réel ni installation via Google Play). Les quatre états des lieux PDF, dont le meublé signé par les deux parties, passent sur API 34 et 36 dans l’exécution dédiée 49487799615. Le parcours général Android passe sur API 34 et API 36 (tentative 2). La capture du premier essai API 36 montre une boîte système « Quickstep isn’t responding » qui intercepte le retour depuis la banque ; le même APK, sans modification ni recompilation, passe lors de la relance. Les deux exécutions sont terminées avec succès. Aucun envoi vers Google Play ni changement de services de production.

| Fichier | SHA-256 |
| --- | --- |
| ImmOptima-Test-v77.apk | 28230003b4e9a2aa2e2f8d156a9eacb3437902e0b592d0f09f1f0b445087c7f0 |
| ImmOptima-Client-Beta-v78.apk | 12d52c2a8941909df4c84aecc6b58599cedfd517f847651751298cd67ae019a5 |
| ImmOptima-Beta-Google-Play-v78.aab | f11f076edac2e20c7f7e7b37dbc397cfff4f4356447c0014a6fbb0baee7112bb |

Certificat identique aux versions précédentes : FED154B7A4201230DABE6C08D1365D471D62464DBBC596CA37C383479CBBEE35. Actifs embarqués comparés aux sources ; variantes client sans déblocage personnel ni achats activés. Les trois fichiers sont fournis à l’utilisateur, sans publication automatique.
