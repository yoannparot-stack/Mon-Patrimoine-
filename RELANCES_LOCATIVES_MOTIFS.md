# Relances locatives guidées — 29 décembre 2026

Évolution à inclure dans la prochaine version, après feu vert de génération. Aucun APK/AAB ni publication généré pour ce lot.

## Parcours

L’entrée existante « Relances de charges » devient « Relances locatives ». Le même formulaire propose six motifs : loyer impayé / paiement partiel charges comprises, charges à payer, régularisation de charges impayée, TEOM impayée, autres charges/taxes récupérables et autre somme locative justifiée.

Le motif adapte le titre, le détail, le périmètre des montants et le mail. Le passage d’un motif à un autre actualise les valeurs disponibles et retire les confirmations de vérification. Les coordonnées connues sont reprises ; une pièce historique conserve son destinataire et sa période. Le courrier affiche la période complète.

Un bouton reprend la dernière période avec un solde positif dans le journal du locataire actuel, y compris les paiements partiels ou l’absence de versement enregistrée. Il ne considère pas les mois absents comme impayés et ne choisit pas une ancienne location ni une échéance future connue. Les paiements cumulés sont repris pour le motif loyer ; les paiements affectés à des charges seules restent à confirmer pour ne pas inventer leur ventilation. La date d’exigibilité reste à saisir si elle n’est pas connue.

La référence peut être un avis, un reçu, une quittance ou une régularisation conservée. L’utilisateur choisit si le document sélectionné est ajouté dans le même PDF. La copie de référence est conservée dans le courrier ; elle n’est pas modifiée par une édition ultérieure du document original. Une quittance intégralement réglée ne permet pas de réclamer une dette sur sa période.

TEOM : reprise du montant seulement si une ligne clairement identifiée TEOM/ordures ménagères existe ; sinon montant à confirmer. Rappel des frais de gestion exclus et de l’absence de double compte des provisions. Le garde-fou existant sur les forfaits est conservé. Autre somme : description et montant explicites, sans création automatique d’une pénalité ou de frais de relance.

## Vérification

Réussite des suites locales `charge-recovery`, `recovery-reasons`, `rental-followup`, `rental-management`, `rental-arrears` ; tests navigateur `recovery-reasons-ui`, `correspondence-context-ui` et `rental-followup-ui`. Vérification de PDF réellement générés et extraits, avec/sans annexe, transfert PDF vers le pont Android simulé, mail TEOM et destinataire sauvegardé, trois formats d’écran (320×568, 393×851, 851×393), champs manquants et changement de motif. Aucun courriel réel envoyé. Les deux nouvelles suites sont ajoutées au workflow pour les futures constructions.

Les essais de ce lot sont réalisés dans Chromium et sur les fonctions JavaScript. L’installation Android sera à recontrôler lors de la prochaine génération autorisée ; les APK V91/V92 déjà distribués restent inchangés.

Références consultées : Service Public F22730 (TEOM) et F31272 (impayés), et fiche impots.gouv.fr « Je suis locataire, mon propriétaire me demande de payer la taxe d’enlèvement des ordures ménagères. Est-ce normal ? ».
