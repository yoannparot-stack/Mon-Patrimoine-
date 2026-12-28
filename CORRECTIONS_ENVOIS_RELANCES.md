# Corrections des envois et relances — 28 décembre 2026

Corrections préparées dans les sources, après les captures de la bêta V90. Aucun nouvel APK ou AAB généré ; aucun déploiement, publication ou courriel réel effectué. L’APK installé conserve son comportement jusqu’à la prochaine génération autorisée.

## Comportement

- Les instantanés transportent la nature du document, sa période, son échéance connue et la présence de l’avis joint. Les courriels distinguent quittance/reçu, avis, régularisation, relance amiable, mise en demeure, bail et état des lieux.
- Une quittance est envoyée pour information, sans demande de retour signé ni rappel de signature. Un nouvel envoi reprend sa pièce conservée. Les demandes de paiement et de signature ont des statuts et actions distincts. La clôture d’un suivi de paiement ne crée aucun encaissement.
- Nom et courriel enregistré du destinataire requis avant partage. Choix parmi les coordonnées correspondant au locataire du document, sans reprise automatique d’un autre locataire. Téléphone facultatif pour le courriel. Les coordonnées historiques restent liées au destinataire concerné.
- Le PDF initial est généré et conservé localement dès la préparation du suivi, avant l’ouverture de la messagerie. Un renvoi reprend ce fichier. Préparer le courriel ne confirme jamais l’envoi.
- Les relances de charges proposent les avis associés aux quittances, les documents conservés, les reçus et les régularisations. Elles reprennent parties, période, charges et échéance déjà connue. Les paiements affectés aux seules charges et la date réelle de communication d’un décompte ne sont pas inventés.
- Les charges seules sont distinguées du loyer. Le montant lié à une source ne peut pas être remplacé par le total loyer + charges. Une quittance réglée ne permet pas de réclamer une dette sur sa période. Le bailleur peut choisir l’avis de la période suivante lorsqu’il existe.
- Le courrier et une copie figée de la pièce source sont réunis dans un même PDF pour le téléchargement et l’envoi. Modifier ensuite l’original ne modifie pas cette pièce conservée.
- Les étapes, intitulés et champs nécessaires des relances sont précisés. Date du nouveau courrier proposée à aujourd’hui, période et échéance reprises de la source, rappel proposé à sept jours ou après une échéance connue plus tardive. Une relance de paiement avant l’échéance enregistrée est bloquée.
- Le cadre de signature du courrier est cliquable et utilisable au clavier. Le pavé de signature passe au-dessus des fenêtres de gestion. Les signatures des pièces de référence ne sont pas modifiées en signant le courrier.
- Export PDF du courrier par le moteur embarqué et le sélecteur d’enregistrement existant, ou téléchargement navigateur direct, sans dépendre d’une fenêtre surgissante. Aucun message n’annonce un enregistrement Android terminé avant validation du sélecteur.

## Vérification

- 35 suites logiques du projet, dont validations des états, paiements et sources de charges.
- Parcours navigateur réels des outils locatifs et du suivi : contacts, états, pièces locales, erreurs de sauvegarde et changement de compte.
- Nouveau parcours de bout en bout : coordonnées obligatoires, message quittance/avis, relance de charges, garde contre un loyer réclamé comme charges, signature par clic, PDF avec référence figée, renvoi et clôture sans modification du journal des paiements.
- Véritable fichier téléchargé dans Chromium, PDF enregistrés et texte extrait avec pdftotext ; PDF du courrier signé d’exemple sur une page, PDF du courrier avec document joint paginé.
- Huit PDF de régression : quittance/avis, signature, baux nus/meublés et états des lieux entrée/sortie, avec contrôle du texte, des montants et des images.
- Correction précédente du bandeau de dossier vérifiée sur cinq largeurs et trois tailles de texte.

Limite : les appels au sélecteur Android et à la messagerie ont été contrôlés par leur contrat dans le navigateur. Les nouvelles sources seront à vérifier dans le prochain APK sur émulateur/appareil après le feu vert. Les tests Android réussis de V89/V90 concernent les binaires précédemment livrés.
