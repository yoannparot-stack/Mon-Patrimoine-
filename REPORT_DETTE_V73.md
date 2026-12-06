# Report des dettes locatives — V73

Un nouveau versement apure les soldes positifs des échéances antérieures enregistrées pour la même occupation et les mêmes parties, dans l’ordre des mois. Le reliquat est affecté au mois choisi. Une option explicite permet de respecter le mois désigné par le locataire. Aucun mois manquant n’est créé à partir d’une simulation et les encaissements historiques ne sont pas redistribués rétroactivement.

Exemple validé : janvier 495 € dus / 480 € réglés ; février idem. Un versement de mars de 480 € affecte 15 € à janvier, 15 € à février et 450 € à mars : reste 45 €. Le total des affectations est exactement égal au versement, en centimes. Une seule sauvegarde conserve les échéances mises à jour ensemble ; un échec rétablit l’état précédent.

Le reçu détaille la dette avant versement, les mois soldés, le montant réellement reçu et le solde restant. Les échéances antérieures soldées peuvent produire leur quittance ; le mois courant reste un reçu partiel tant qu’il n’est pas intégralement réglé. Un versement entièrement absorbé par les arriérés produit aussi un reçu de répartition. La date d’établissement manuelle et l’export PDF natif isolé sont conservés.

Les doublons ambigus, les identités discordantes et les versements antidatés par rapport aux mouvements concernés bloquent l’affectation. Un paiement réparti ne peut pas être supprimé ou corrigé isolément : cela évite de désynchroniser ses contreparties. La modification globale d’un versement réparti n’est pas incluse dans cette version. Les autres corrections de périodes restent disponibles.

Validation : tests de calcul dédiés (dont centimes, paiement insuffisant pour les arriérés, apurement intégral, désignation explicite, occupations distinctes, doublons, absence de mutation), parcours de saisie mobile et PDF relu automatiquement. Les vérifications de compilation, de signature et d’installation sont consignées avec la livraison.

## Vérification de livraison

- Source compilée : `72f8befff19014678b71df2044334c8c0057a5e2` ; build `47659204699`, compilation personnelle et client réussies, tests JavaScript / navigateur / PDF et règles cloud réussis.
- APK personnel V73 : SHA-256 `ca4ded7874e9c4c44d4b1c445d6bf4fc32898a77bec66fe4e50bc23287549989`, 8 046 166 octets. Les trois sources index/rental-management/document-design ont été comparées octet par octet aux fichiers embarqués.
- Certificat de mise à jour identique à V71 : SHA-256 `FED154B7A4201230DABE6C08D1365D471D62464DBBC596CA37C383479CBBEE35`.
- Vérification native ciblée : run `47659284762`, job `146112853607`, artefact `15991633182`, Android API 34. APK exact installé, transfert réparti 15/15/450, document préparé, date manuelle 09/03/2026, impression Android réellement enregistrée dans le stockage, fichier récupéré et rouvert. Une page A4 ; 30/525/480/450/45 € présents ; aucun formulaire ni rapport bancaire ; données du portefeuille inchangées par l’impression.
- Les tests Android généraux API 34/36 déclenchés automatiquement par le build sont distincts du contrôle ciblé ci-dessus ; leur état ne constitue pas la preuve du PDF de report de dette.
- Client V74 : APK SHA-256 `c5f895cd23f43464214d346163e4aed09d69a7804c7407f7cba361724602067f` ; AAB `1e4f897d84acd8dd90d44dd241fcaf810b7f16ddbf4afb9fcb26f0ba07b7335d`. Aucun envoi Google Play ni achat réel.
