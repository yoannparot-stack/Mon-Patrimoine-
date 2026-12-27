# Lot livré — APK V87 et bêta V88

Livrables générés et sauvegardés. Tous les contrôles sur Android 14 et 16 ont réussi, y compris les PDF, la bêta et les notifications. Référence : `INTEGRATION_V87_V88.md`. Le service de mise à jour des modèles reste à activer côté Firebase.

Feu vert explicite de l’utilisateur : intégrer la veille juridique avec la même harmonie visuelle et générer l’APK ainsi que la bêta avec tout le lot en attente. Cette autorisation remplace les anciennes instructions d’attente reproduites plus bas. Le catalogue juridique serveur reste non déployé faute d’accès Firebase connecté ; la rubrique d’information juridique utilise les flux publics existants et la sélection sourcée. Ne pas présenter le service de modèles comme actif tant que son déploiement et sa première publication revue ne sont pas vérifiés.

La veille apparaît dans Actualités & conseils : filtre Juridique, synthèses, publics concernés, dates de publication/mise à jour et d’application distinctes, actions à envisager, source, marquage comme lu et compteur compact dans le dashboard. Aucun envoi de notification ou de courrier à un tiers.

---

Historique du lot préparé :

# Lot en attente — courriers de charges, présentation locative et mises à jour juridiques

Instruction du 27 décembre 2026 : intégrer le tout **sans générer d’APK ni de bêta**. Aucun déploiement serveur n’est lancé. Toutes les modifications de préparation portent [skip ci]. Les livrables V85 / V86 déjà fournis restent inchangés.

## Ajouts préparés

- Relance amiable et mise en demeure de charges : période, décompte, paiements affectés, solde exact, date, délai demandé après réception, justificatifs et signature. Reprise explicite d’une régularisation conservée avec coordonnées historiques ; aucun impayé déduit automatiquement, aucun nouveau paiement créé, aucun envoi automatique ni frais de relance ajouté.
- Garde-fous sur les régularisations et forfaits, les dates d’exigibilité, la communication du décompte et la vérification des paiements/échéanciers. Les copies et le brouillon restent dans le dossier du bien et dans les sauvegardes.
- Présentation harmonisée des loyers/quittances, dossier logement et outils bailleur : en-tête bleu nuit, onglets alignés, cartes blanches et formulaires plus lisibles sur mobile.
- Liens vers les champs manquants : ouverture de toutes les rubriques fermées, focus, repère visuel et mise à jour des listes à mesure de la saisie.
- Catalogue juridique et récupération automatique des versions revues ; veille quotidienne des sources officielles préparée côté serveur, sans validation automatique des évolutions. Versions et dates des modèles, repli hors ligne, conservation de l’édition des documents déjà établis et signalement des modèles à revoir ou nécessitant un moteur plus récent.

**Activation restante :** le service de catalogue/veille doit être mis en ligne et un premier catalogue revu doit être publié. Ces opérations n’ont pas été effectuées. Voir `LEGAL_UPDATES_OPERATIONS.md` pour le fonctionnement et la procédure concrète. Une future version de l’application devra inclure les scripts préparés pour que les téléphones puissent utiliser ce mécanisme.

Les tests ciblés sont décrits dans `LEGAL_UPDATES_OPERATIONS.md`. Attendre un nouveau feu vert explicite avant toute génération Android.

---

Historique du lot livré précédemment :

# Lot terminé — APK V85 / bêta V86

Livrables générés et sauvegardés ; vérification Android 14 et 16 réussie. Référence : `INTEGRATION_V85_V86.md`. Aucun point de ce lot ne reste en attente de génération.

Feu vert explicite de l’utilisateur : générer l’APK et la bêta avec toutes les corrections ci-dessous, y compris le guidage de l’état des lieux. Les mentions d’attente ci-dessous retracent les instructions antérieures ; cette autorisation les remplace. Aucun dépôt Google Play n’est demandé.

## Aide de l’état des lieux

Le bloc d’erreur présente chaque champ manquant sous forme d’action cliquable. Le clic ouvre les rubriques et sous-rubriques fermées, place le champ au centre et lui donne le focus. Les champs sont marqués et la liste se met à jour pendant la correction, sans modifier la copie sauvegardée ni enregistrer automatiquement le brouillon. Couverture : coordonnées, dates entrée/sortie, états pièce par pièce, compteurs, clés, mobilier retenu. Aucune valeur n’est remplie automatiquement. Vérification `tests/inspection-help-ui.cjs`.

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

## Quittances et suivi locatif — 22 décembre 2026

Aucune compilation autorisée. Ces corrections s’ajoutent aux changements ci-dessus.

- Impression A4 des documents locatifs : marges internes, paragraphes, avis et signature rééquilibrés, sans hauteur imposée ni contenu masqué. Cas de régression : 1 080 € encaissés pour 540 € dus, excédent explicite, quittance + avis suivant + date manuelle + signature sur une page. Les documents longs peuvent toujours se répartir naturellement sur plusieurs pages.
- Suivi locatif : en-tête bleu nuit, statut du mois distinct, six onglets en grille régulière, explications secondaires repliables, actions séparées. Pas de bouton de versement groupé quand aucun versement n’est sélectionnable. Accès principal à la copie conservée quand elle existe.
- Copies : un export PDF conserve son instantané (date, période, avis, signature), sans dupliquer un instantané identique ni modifier les encaissements. La copie se rouvre depuis l’historique, le suivi et le dossier documentaire. La consultation ne réinitialise plus les signatures. Les retouches portent sur l’aperçu, jamais sur la copie déjà conservée. Le dossier permet de retirer une copie explicitement ; le plafond existant de 30 copies et la limite de taille restent protégés. La conservation ne prouve pas l’enregistrement effectif du PDF dans Android.
- Les anciens PDF non conservés dans le dossier ne peuvent pas être récupérés rétroactivement par l’application : un nouvel exemplaire reste possible depuis l’encaissement.

Validation : tests de calculs locatifs, répartition de dette et intégration ; parcours du pilotage et des copies ; régression `tests/rental-retrieval-ui.cjs` (PDF A4 et accès aux copies signées, aucun paiement supplémentaire, réexport sans doublon, largeurs 320/393/430). Le sélecteur d’enregistrement Android sera à revérifier sur le prochain APK autorisé ; aucun nouvel APK/AAB n’a été construit ici.
