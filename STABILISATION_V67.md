# ImmOptima — étape 3 : corrections et stabilisation

1er décembre 2026 · Base V65 personnelle / V66 client · Candidate V67 personnelle / V68 client.

Le titulaire indique que l’étape 2 est bonne et autorise le passage à l’étape 3. Cette validation est enregistrée comme son retour ; cette passe ne représente pas une nouvelle exécution des services Google réels.

## Corrections de stabilisation

| Défaut confirmé | Comportement de la candidate |
| --- | --- |
| Un bien archivé peut réapparaître dans les vérifications mensuelles. | Les archives sortent des tâches du mois. Leur fiche, leurs documents et leur loyer de référence restent conservés ; la réactivation rétablit le suivi. |
| Une sauvegarde de fiche attend une vérification d’accès, puis écrit après fermeture, changement de compte ou remplacement du portefeuille. | La fiche et son compte d’origine doivent toujours correspondre à la demande. Une fermeture annule la poursuite ; un contexte devenu obsolète exige de rouvrir la fiche. |
| Les champs changent pendant l’attente ou le bouton est pressé deux fois. | Une saisie modifiée doit être confirmée par un nouvel enregistrement. Deux soumissions simultanées produisent une seule modification. |
| Deux ouvertures de fiches se terminent dans l’ordre inverse des réponses d’accès. | Seule la demande la plus récente peut ouvrir la fiche. Une demande fermée ou devenue étrangère au compte ou à la page est ignorée. |
| Un ancien formulaire de crédit ou d’épargne reste présent après changement de compte. | Les formulaires refusent d’écrire dans le nouveau contexte. Le client rouvre le dossier voulu. |
| L’écriture du patrimoine réussit, mais celle des métadonnées de synchronisation échoue ensuite. | Les deux écritures locales sont traitées avant de confirmer l’enregistrement ou de lancer une sauvegarde externe. L’échec restaure la copie précédente et son état de synchronisation ; la saisie reste disponible pour réessayer. |

## Recette ciblée

La suite `tests/stabilization-ui.cjs` exécute douze scénarios sur la version personnelle et sur les sources client isolées : archive et réactivation, fermeture/reprise du brouillon, changement de compte pendant la vérification, modification des valeurs pendant l’attente, remplacement du portefeuille, ordre inverse d’ouvertures, fermeture d’une ouverture en attente, formulaires de crédit et d’épargne issus d’un autre compte, double soumission et deux points d’échec du stockage avec reprise et rechargement.

Les réponses d’accès retardées et les erreurs de quota sont provoquées sur des données fictives. Les opérations utilisent le DOM et le stockage réels du navigateur. Les règles sur les archives sont aussi couvertes dans les tests métier. La chaîne de compilation doit réussir la nouvelle suite dans les deux variantes ; son code de retour participe au résultat global de la recette.

Les 28 suites métier existantes et les neuf suites client précédentes restent dans la recette. Les contrôles de sauvegarde vérifient que l’état local est conservé après une erreur et qu’aucune confirmation ou demande de sauvegarde externe ne précède la validation des écritures locales. Les documents, versements successifs, occupations, historique, périodes, signatures et accès précédents sont conservés.

## Livraison et périmètre

La candidate doit être compilée et vérifiée dans la chaîne Android avant livraison. Les scénarios Android détaillés couvrent la version personnelle ; la version client a des contrôles natifs d’installation et démarrage sans débogage, et ses parcours détaillés passent dans le navigateur mobile. Les APK gardent la signature persistante utilisée sur les versions précédentes.

La V67 personnelle est destinée au téléphone principal du titulaire. La V68 client s’utilise sur un appareil de test distinct : même identifiant Android, droits commerciaux conservés. Une sauvegarde précède la mise à jour ; aucune désinstallation n’est nécessaire.

Cette étape ne publie pas l’application, n’active ni achats ni nouveau service payant et ne modifie pas les modalités d’assistance par e-mail. Les validations opérationnelles déjà rapportées par le titulaire et les preuves automatisées de cette passe restent identifiées séparément.

## Validation finale de la candidate

La chaîne https://github.com/yoannparot-stack/Mon-Patrimoine-/actions/runs/46762991059 est entièrement réussie : compilation, règles cloud, scénarios complets de la personnelle sur Android 14 / API 34 et Android 16 / API 36, installation et démarrage natifs de la bêta client sur ces deux API. Les parcours client détaillés sont contrôlés dans le navigateur mobile. Les douze cas de stabilisation passent dans les deux variantes, ainsi que les 28 suites métier et les suites de régression existantes.

Source applicative compilée : `2e2883cff6f3a28384b940a6ae178401973efa61`. Les 25 fichiers applicatifs personnels et les 30 fichiers de préparation client sont identiques aux sources de la candidate dans les APK/AAB. Le certificat de signature persistant est conservé : `FED154B7A4201230DABE6C08D1365D471D62464DBBC596CA37C383479CBBEE35`.

- ImmOptima-Test-v67.apk — 8033878 octets — SHA-256 `3c9a3b23ad50076b2e00b287cb9d8d4d44d6e880e72f2444ce0eb70a513796ab`.
- ImmOptima-Client-Beta-v68.apk — 6525835 octets — SHA-256 `cc619fd4ffc3dcb34bb770bd47c62aa0fd598a20ce9d90348d4d5bf127106b47`.
- ImmOptima-Beta-Google-Play-v68.aab — 6424853 octets — SHA-256 `a85ffb2ad22f789d6481be986ca7eafe4872a143fdff334d64a3e1669bab6d4c`.

Les APK installées par la recette sont les fichiers de cette compilation. Les simulations d’accès et de stockage restent distinguées de la validation de l’étape 2 annoncée par le titulaire. La candidate n’est pas publiée sur Google Play.
