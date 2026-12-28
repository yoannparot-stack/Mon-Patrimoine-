# ImmOptima — intégration locataire et préparation V89 / V90

Autorisation utilisateur du 28 décembre 2026 : intégrer les évolutions, vérifier et générer l’APK. Aucun dépôt Google Play ni envoi à un locataire demandé.

## Intégration dans les écrans existants

- Dossier du bien et pilotage : coordonnées du locataire, candidatures locales avec pièces PDF/JPEG/PNG, équipements et garanties, préparation annuelle par bien et détenteur.
- Bail, document locatif et état des lieux : préparation d’un PDF initial conservé localement, ouverture du partage Android avec destinataire et message, confirmation manuelle de l’envoi, attente de retour, rappel/relance et ajout du PDF signé reçu. Aucun code, certificat ou preuve d’identité présumé ; aucun espace locataire hébergé.
- Le PDF initial reste distinct du PDF retourné ; la relance reprend le PDF initial. Les coordonnées historiques ne sont pas remplacées par celles du locataire courant. Les rappels passent par le mécanisme existant et disparaissent du suivi actif après réception/annulation.
- Les pièces restent sur l’appareil dans le stockage local déjà utilisé. Le dossier complet doit être exporté pour transférer les fichiers ; la sauvegarde du patrimoine conserve leurs références. Aucune collecte de documents sensibles via serveur public.
- La candidature est saisie depuis les informations reçues et un formulaire texte vierge peut être transmis ; aucune page publique de dépôt. La sélection est manuelle.
- Fiscalité : reprise des flux réellement renseignés, attestations de crédit, détention et régime déclarés, liste des vérifications et exports CSV/JSON. Les encaissements incluant les charges ne sont pas annoncés comme une base fiscale à reporter. Aucun calcul d’impôt, abattement, amortissement ou dépôt de déclaration.
- Banque : import CSV et propositions de rapprochement à confirmer, contrôle des doublons et affectation des paiements existants. Aucune connexion bancaire automatique ni prestataire payant ajouté.
- États des lieux : photos, constats et signatures sur smartphone conservent le moteur existant.

## Corrections de compatibilité

La fiche du bien conserve sa hauteur minimale de graphique. La fiabilité des données est intégrée à l’aide existante pour éviter le recouvrement de son bouton. Les menus natifs WebKit sont remplacés visuellement par des sélecteurs standards avec flèche et largeur contenue ; les options restent sélectionnables. Pas de masquage global des débordements.

## Vérification

Tests déterministes des états d’envoi, relance et réception, contacts historiques, fichiers locaux et échecs de sauvegarde. Parcours navigateur réels, matrices d’affichage, préparation client isolée, compilation Android et tests sur APK installé.

Le moteur PDF embarqué utilise pdfmake 0.2.20, html-to-pdfmake 2.5.32 et les polices Roboto, avec leurs licences incluses. Aucun serveur ne reçoit les documents. La mise en page de la pièce jointe est adaptée au moteur embarqué ; le texte complet, les montants, les images de signature et la pagination sont contrôlés. Les tests natifs vérifient la génération du PDF réel et son texte, le partage Android et l’absence de faux statut envoyé. Aucun courriel réel n’est envoyé dans les tests. Les services Firebase non déployés et les achats de production ne sont pas activés par cette livraison. Le coût et le fonctionnement d’une messagerie propre au téléphone restent indépendants de l’application.

Statut de livraison : compilation signée et les huit jobs de vérification GitHub Actions réussis. Source APK : b54ba0785e7c81589bc36cb7f4968c3ba4f0c090.

Exécution : https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/52265482408

Contrôles réussis : 35 suites logiques locales ; parcours navigateur du workflow ; 306 contrôles de rendu par moteur Chromium, Firefox et WebKit ; installation, pilotage et parcours complets sur émulateurs Android API 34 et 36. Les parcours natifs vérifient les PDF locatifs, quatre états des lieux et le PDF du suivi avec partage Android, conservation locale et confirmation explicite. Ces résultats ne garantissent pas l’absence de défaut sur tous les téléphones.

Livrable personnel : ImmOptima-Test-v89.apk, 9 452 884 octets.
SHA-256 : a30ce906e9225a3617e4297a24aefe2abf47893d56dfc4a56d02372904936e48.
Les ressources JavaScript ajoutées dans l’APK ont été comparées aux sources validées. La bêta V90 et son AAB sont disponibles dans les artefacts du même workflow ; aucune publication Play effectuée.
