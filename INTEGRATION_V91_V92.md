# ImmOptima V91 personnelle / V92 bêta — préparation du 28 décembre 2026

Périmètre autorisé : harmoniser les saisies, signaler les informations obligatoires manquantes, simplifier l’offre d’achat, proposer son envoi avec PDF et clarifier les statuts du pilotage ; intégrer également les corrections d’envois et relances du précédent lot. Générer les deux APK, sans publication Google Play.

## Comportement livré

- Présentation commune des champs dans les formulaires : repères pour un champ à compléter, renseigné ou invalide, focus visible, contrastes et bordures cohérents, compteur des seuls champs nécessaires à l’action. Le simulateur conserve son format compact et son résultat en direct.
- Les règles de brouillon restent distinctes des conditions de génération d’un document. Les champs utiles à une analyse ne deviennent pas tous nécessaires pour enregistrer un bien. Les erreurs offrent des liens vers les champs et ouvrent les sections repliées ; les compteurs se mettent à jour pendant la saisie.
- Offre : identité et coordonnées de l’acheteur, destinataire, bien désigné, prix, lieu, date et validité clairement repérés. Adresse postale du vendeur facultative pour l’offre. Détails de financement repliés et facultatifs : apport, montant, durée, taux et délai. Le choix du recours à un prêt est conservé ; l’absence de détails ne déclare jamais un achat comptant. La condition de prêt reste exprimée lorsque cette option est choisie, avec ses modalités à préciser avec le notaire.
- Le prix n’est pas reproduit une seconde fois lorsqu’il a simplement été ressaisi dans les précisions. Changer de bien actualise les informations préremplies sans écraser un prix de négociation saisi manuellement.
- Envoi d’offre / demande de financement par partage Android du PDF affiché, signatures incluses, à une adresse vendeur/agence/conseiller explicitement renseignée. Les coordonnées du locataire ne sont pas réutilisées pour cet envoi. Aucun envoi automatique ni prétention de preuve d’envoi.
- Pilotage : vert pour les encaissements renseignés et sans échéance enregistrée arrivée à traiter ; orange pour les saisies absentes ou les échéances ; rouge pour les paiements partiels/invalides/nuls renseignés. Les messages précisent leur périmètre et proposent un accès à l’encaissement ou à l’échéance concernée.
- Trésorerie : état explicite des hypothèses manquantes et des soldes prévisionnels négatifs, accès direct au bien et à ses hypothèses. Une absence de données n’est pas présentée comme un impayé ni comme une projection positive ; un scénario négatif ne démontre pas un découvert bancaire.
- Le lot précédent est inclus : messages locatifs adaptés, coordonnées enregistrées requises, PDF initial conservé, relance avec pièce liée, signature cliquable et export PDF sans dépendance à une fenêtre surgissante.

## Sources de la simplification de l’offre

Vérification des fiches officielles Service Public F2753 (offre d’achat, revue du 16 octobre 2026) et F188 (condition de financement dans la promesse, revue du 24 août 2026), consultées le 28 décembre 2026. Les précisions financières facultatives de l’offre ne sont pas confondues avec les modalités à préciser dans l’avant-contrat.
https://www.service-public.gouv.fr/particuliers/vosdroits/F2753
https://www.service-public.gouv.fr/particuliers/vosdroits/F188

## Vérification et livraison

Suites locales logiques, tests des formulaires/offre/pilotage et matrice Chromium : réussis avant construction. La matrice comprend 306 contrôles sur neuf configurations de largeur et taille de texte. Les contrôles navigateur complets, la construction signée, l’installation de la bêta et les parcours sur APK installé réussissent sur émulateurs Android 14 (API 34) et Android 16 (API 36). Les huit tâches de validation du workflow sont réussies. Les essais natifs vérifient notamment l’enregistrement et la réouverture des PDF, les états des lieux d’entrée/sortie nus et meublés signés, le partage de l’offre avec PDF, les détails financiers facultatifs et les trois états du pilotage. Les notifications, leur refus/autorisation et l’ouverture depuis une notification sont vérifiés. La tâche de pilotage API 36 a nécessité une relance après une interruption du transport de test CDP (« Promise was collected »), survenue après le succès de la notification réelle ; la relance complète est réussie.

Source construite : `4cec571ba75df435c1233ff337ea72494e13ee10`.
Exécution : https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/52343709317

Livraisons conservées dans la Bibliothèque :
- `ImmOptima-Test-v91.apk` — 9 465 172 octets ; SHA-256 `eebf424729fc8a61429502436920129018a8fa09741130864c62846fce779dce`.
- `ImmOptima-Client-Beta-v92.apk` — 7 838 345 octets ; SHA-256 `0840f2cc8efa4e23be0b94ed32f18984fae6114d0ec29c0e5c63ba8225a661ea`.

Les ressources embarquées ont été comparées aux sources attendues : 14 modules du paquet personnel et les 53 ressources préparées de la bêta. Les tests documentent les scénarios exercés ; ils ne constituent pas une garantie d’absence de défaut sur tout appareil.

Les tests utilisent des personnes fictives et des adresses example.invalid. Aucune publication Play, aucun achat, aucun courriel réel et aucun déploiement Firebase ne font partie de cette livraison.
