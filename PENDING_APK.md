# Corrections en attente du prochain feu vert APK

Statut : correction préparée dans le code et vérifiée, sans génération d’APK ni de bêta. Attendre une nouvelle autorisation explicite de l’utilisateur avant toute compilation. Les livrables V83 / V84 déjà fournis restent inchangés.

## Dashboard — carte sous la barre d’aide

Signalement du 22 décembre 2026 : avec le suivi mensuel et le rappel de financement, la carte « Capital remboursé » passe sous la barre d’aide. La hauteur imposée à la grille pouvait être inférieure à la somme des hauteurs minimales des quatre cartes. Le calcul se fondait aussi sur une coordonnée affectée par le défilement.

Correction dans `visual-refresh.js` : calcul de la hauteur réellement nécessaire aux cartes et de la limite réelle des barres fixes ; légère adaptation des espacements supérieurs quand elle permet de tout conserver sur un écran sans réduire les textes ; défilement naturel avec réserve complète sous la barre d’aide lorsque la hauteur reste insuffisante. Le défilement ne doit plus faire grandir artificiellement la grille lors d’un nouveau calcul. Aucun changement de données ou de formule financière.

Vérifications : défaut reproduit avant correction à 393 × 820, avec débordement de la grille de 29 pixels et recouvrement par la barre d’aide. Après correction, les quatre cartes sont entièrement au-dessus de la barre sur cette taille. Test avec 12 biens, 6 crédits, rappel de crédit incomplet et solde négatif, sur dix tailles mobiles ; dernière carte atteignable et ouvrable, ajustement stable après défilement, aucune modification du patrimoine. Le contrôle des six présentations et de leur navigation réussit également. Tests : `tests/dashboard-clearance-ui.cjs` et `tests/visual-refresh-ui.cjs`.

Empreinte SHA-256 du fichier de présentation préparé : `3a5725ea1753b2d3125347c1a2f14b48bc86b9b971c4b4a749d35a27749806a2`. Le contrôle d’intégrité est mis à jour pour la prochaine compilation autorisée. Tous les commits de cette préparation portent [skip ci] afin de ne pas lancer de génération.

## Navigation et menu Plus

Pilotage locatif remplace Optimisation au cinquième emplacement de la barre basse. Le libellé visible court est « Pilotage » et le nom accessible reste « Pilotage locatif ». Le bouton ouvre le suivi existant (mois, échéances, trésorerie, dossier, dépenses et année). Sa sélection est restaurée correctement à la fermeture ou au retour ; les protections des formulaires non enregistrés restent actives.

Optimisation reste accessible depuis Plus. Ce menu est regroupé en « Mes outils immobiliers » (Actualités & conseils, Optimisation, Épargne et autres dettes, Analyses avancées) et « Aide et compte » (Compte et paramètres, Aide et tutoriel). La zone « Mes données » conserve Sauvegarder et Importer. Les sous-titres des actualités et d’Optimisation décrivent leur véritable usage.

Aperçu produit par capture du code réel en affichage mobile, avec données d’exemple, sans génération d’APK. Tests : `tests/plus-navigation-ui.cjs` couvre les rubriques, les accès, la sélection de navigation, Retour, sauvegarde/tutoriel/compte, annulation d’un brouillon et les largeurs 320/360/393/430 ; `tests/management-pilot-ui.cjs` conserve la couverture du pilotage complet. Les attentes de navigation des régressions principales sont adaptées à cet échange. Ces changements s’ajoutent à la correction du dashboard ci-dessus et restent en attente du feu vert APK.
