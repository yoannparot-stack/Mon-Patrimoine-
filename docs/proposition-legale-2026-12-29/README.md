# Pages légales — proposition du 29 décembre 2026

La fiche commerciale reste en attente. Aucun fichier de l’application, paramétrage distant, abonnement ou déploiement n’est modifié par ce dossier. Les pages actuelles de bêta restent distinctes de cette proposition.

## Livrables

- `PROPOSITION-PAGES-LEGALES.md` : cinq textes complets à relire et compléter.
- `apercu-pages-legales.html` : aperçu local mobile sans requête réseau ni formulaire actif ; ce n’est pas un site publié.
- `textes-proposes.json` : mêmes textes structurés pour une intégration ultérieure.

## Points de décision avant publication

1. Confirmer l’identité d’éditeur et les références d’immatriculation exactes. Le SIREN communiqué est repris ; aucun SIRET, numéro de TVA ou statut d’assujettissement n’est déduit.
2. Confirmer l’adresse de domiciliation et le téléphone professionnel à afficher. Le contact d’assistance reste le mail. Le souhait de ne pas afficher les coordonnées personnelles ne permet pas de supprimer les mentions légalement obligatoires. La domiciliation éventuelle doit être effective, pas fictive.
3. Identifier les hébergeurs du site et de chaque fonction connectée, leurs entités contractantes, régions, transferts et garanties. Le code `europe-west1` ne prouve pas une localisation exclusive de tous les traitements en Europe.
4. Définir les durées de conservation et en vérifier la mise en œuvre pour compte, sauvegardes, demandes d’assistance, journaux, achats et reçus de suppression. Ne pas afficher un délai de purge théorique comme une purge déjà active.
5. Choisir et adhérer à un médiateur de la consommation compétent avant commercialisation auprès de consommateurs ; renseigner ensuite ses coordonnées. Aucun abonnement à un médiateur n’est engagé ici.
6. Finaliser les fonctions/prix/limites gratuit/essai/Premium et la confirmation de contrat, les écrans de renouvellement/résiliation/rétractation et l’encadré réglementaire de garantie pour la fourniture continue réellement proposée. Les textes commerciaux restent préparatoires tant que les achats ne sont pas activés.
7. Vérifier la suppression réelle dans l’application et depuis le web. Dans le dépôt examiné, `account-deletion/config.json` contient `enabled:false` et aucune URL. Le mode de la notice actuelle est manuel par mail, avec une procédure non déclarée vérifiée. Le code d’une variante serveur ne prouve pas son déploiement ou son activation.
8. Pour les données de locataires/candidats confiées à un service connecté, qualifier les rôles et établir l’annexe de sous-traitance adaptée si l’éditeur agit pour le bailleur. Prévoir objet/durée, finalités, catégories, instructions, confidentialité, sécurité, sous-traitants ultérieurs, localisation/transferts, assistance aux droits et incidents, restitution/effacement et modalités d’audit. Ne pas présenter ces clauses comme une convention déjà signée.

## Sources officielles consultées

- Mentions légales : https://entreprendre.service-public.gouv.fr/vosdroits/F37351?lang=fr
- Information RGPD : https://www.service-public.gouv.fr/entreprendre/vosdroits/F24270
- Applications mobiles : https://www.cnil.fr/sites/default/files/2025-04/recommandation-applications-mobiles-modifiee.pdf
- Rôles RGPD : https://www.cnil.fr/fr/rgpd-comment-bien-identifier-son-role
- Sous-traitance, article 28 : https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4
- Médiation : https://entreprendre.service-public.gouv.fr/vosdroits/F33338
- Obligations de médiation : https://www.economie.gouv.fr/mediation-conso/vous-etes-un-professionnel/vos-principales-obligations-0
- Rétractation : https://www.economie.gouv.fr/particuliers/mes-droits-conso/bien-consommer/vente-distance-tout-savoir-sur-votre-droit-de-retractation
- Information précontractuelle : https://www.legifrance.gouv.fr/codes/id/LEGISCTA000053310508/2026-06-19
- Garantie continue, L224-25-12 : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044132956/2026-09-04
- Encadré de garantie, D211-4 : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045981112/2026-11-01
- Suppression du compte Google Play : https://support.google.com/googleplay/android-developer/answer/10144311?hl=fr

Les textes sont une base rédactionnelle, pas une déclaration de conformité ou une validation juridique finale. Les obligations applicables doivent être vérifiées sur l’offre et les traitements effectivement ouverts, puis les passages bloquants complétés avant publication.
