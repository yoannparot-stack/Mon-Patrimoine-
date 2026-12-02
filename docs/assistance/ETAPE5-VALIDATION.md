# Étape 5 — guide client et assistance : clôture de préparation

Finalisée le 2 décembre 2026 à partir des sources validées V69 personnelle / V70 client, commit de départ `e599b274b9cf41dcf587c4b3e35534db9f8def4b`.

## Livrables

- Démarrage rapide en huit parties, dans l’aide locale et dans un support client autonome.
- FAQ de 22 questions, dans l’application et en document indépendant.
- Quatorze modèles d’e-mails : qualification, démarrage, calculs, documents, périodes/occupations, charges, PDF, sauvegarde/import, compte, accès, achat/restauration, suppression, anomalie confirmée et correction/clôture.
- Procédure interne de diagnostic et suivi CSV vierge, sans faux ticket ni résultat prérempli.
- Guide HTML autonome et dossier ZIP séparant les fichiers destinés au client des supports internes de l’éditeur.

## Intégration dans les sources

Depuis Besoin d’aide, accès au guide et à la FAQ. Recherche locale enrichie pour guide/FAQ/assistance et récapitulatif annuel. Le récapitulatif annuel gratuit possède une entrée directe, sans imposer l’ouverture préalable d’un outil Premium. Le panneau de blocage multi-biens conserve un accès au guide et à l’assistance sans ouvrir de droits supplémentaires.

Le guide et la FAQ fonctionnent hors connexion. Le lien d’assistance prépare un e-mail dans l’application de messagerie avec un modèle vide ; aucune donnée du patrimoine n’y est jointe ou injectée. Aucun message n’est envoyé automatiquement. Le contact reste exclusivement immoptima12@gmail.com. Aucun téléphone ni adresse privée n’est ajouté aux supports.

## Contrôles effectués

- Recherche locale : mots-clés, accents, destinations, absence de résultat et actions habituelles conservées.
- Synchronisation de chaque section du guide et chaque réponse entre l’application et les documents Markdown contrôlée.
- Guide/FAQ testés sur les sources personnelles et une préparation client isolée, sans compilation Android.
- Formats mobiles 320, 393 et 430 px, sections déroulantes, clavier, focus, Échap et retour de l’application vérifiés ; captures relues.
- Consultation hors connexion sans requête réseau ni appel natif, sans modification du patrimoine ni du stockage ; brouillon d’e-mail sans donnée patrimoniale et sans envoi.
- Accès au récapitulatif annuel sans abonnement testé avec un bien ; guide accessible depuis le blocage multi-biens et blocage conservé à sa fermeture.
- Régression de navigation existante réussie : recherche, formulaires, retour, clavier, aide sur sept pages et absence d’achats activés.
- Préparation client, états du compte et contrôles juridiques existants réussis ; configurations d’achat et de suppression automatique toujours désactivées.
- HTML autonome ouvert hors connexion, 22 FAQ et trois largeurs vérifiées. Archive contrôlée par empreintes SHA-256, sans APK ni AAB.

## Respect de la demande et limites

Aucun APK ou AAB n’est généré dans cette étape. Les modifications sont sauvegardées dans un commit portant `[skip ci]` pour éviter la compilation automatique. Les APK V69/V70 déjà livrées ne sont pas modifiées et ne contiennent pas cette nouvelle aide. Un prochain lot Android devra incrémenter les versions et refaire sa validation native avant livraison.

Cette clôture concerne la préparation des supports et leur intégration dans les sources. Aucune invitation, réponse client, transaction, publication ni modification des services de production n’est exécutée. Le fonctionnement réel de la boîte mail et la résolution auprès d’un client extérieur ne sont pas certifiés par ces tests. La recette Android du futur binaire sera effectuée lors de sa génération demandée ultérieurement.
