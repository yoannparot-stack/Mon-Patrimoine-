# Actualités, conseils et bonnes pratiques — intégration sans APK

Périmètre validé : brèves immobilières réelles, conseils de professionnels et ressources vidéo, accessibles depuis le Dashboard et Plus. Aucune des autres pistes de l’analyse commerciale/patrimoniale n’est ajoutée. Aucune génération d’APK, de bêta ou d’AAB ; versions et services de production inchangés.

## Comportement

- Accès « À lire » avec titre sur le Dashboard ; bouton « Actus » près des filtres sur les écrans courts pour préserver les quatre cartes et la navigation. Page modale « Actualités & conseils », fermable par bouton et Retour ; accès depuis Plus.
- Rubriques Tout / Actualités / Conseils pratiques / Vidéos. Chaque carte conserve source, domaine, dates de publication/mise à jour lorsqu’elles existent et date de vérification de la sélection. Aucun contenu sans date n’est présenté comme publié aujourd’hui.
- Sept brèves sélectionnées et paraphrasées en trois phrases, sur des pages lues le 19 décembre 2026. ANIL/ADIL, Service Public, Insee et catalogue de tutoriels du réseau de notaires AND. Le lien vidéo ouvre ce catalogue de vidéos, pas une vidéo arbitraire ou non vérifiée.
- Flux Service Public, Économie et ministère du Logement : consultation à l’ouverture, hebdomadaire par défaut, quotidienne au choix et bouton Actualiser. Pas de service permanent, de notification ou d’envoi en arrière-plan. La présence d’une nouvelle publication hebdomadaire n’est pas garantie.
- Les nouveaux éléments RSS reprennent le titre et un extrait du résumé source (jusqu’à quatre phrases, parfois plus court) ; ils n’inventent ni commentaire juridique, ni date d’entrée en vigueur, ni explication absente de la source. Les projets et leurs modalités sont à consulter dans les publications d’origine.
- Cache public local, limité en taille, indépendant du portefeuille. Hors connexion ou en cas d’échec partiel : sélection conservée et état explicite. Les articles et vidéos externes nécessitent internet. Liens HTTPS de sources identifiées ; aucun article complet ni vidéo n’est réhébergé.
- Android : passerelle à trois URL fixes, origine interne contrôlée, redirections bornées sur le domaine de chaque source, délais et taille limités, aucun paramètre de patrimoine transmis. Navigateur : accès direct aux flux si CORS autorisé ; sinon sélection conservée.

## Vérification

- Les trois flux officiels ont répondu HTTP 200. Lecture réelle : 3 publications pertinentes Service Public, 2 Économie et 1 Logement lors du contrôle (chiffres non contractuels).
- tests/news.cjs : liens approuvés, dates invalides/futures rejetées, dédoublonnage des URL de suivi, dates d’origine et absence de mutation.
- tests/news-ui.cjs : filtres, résumés, liens, dates, RSS dc:date, contenus malveillants inertes, réponses tardives ignorées, échec partiel et total, cache/rechargement, Retour, Plus, petites largeurs, données du portefeuille inchangées.
- tests/ui.cjs complet : parcours existants, sauvegardes/imports, finances, courbes et disposition 320 × 568 réussis après adaptation compacte.
- tests/client-preparation.cjs : nouveaux actifs inclus dans les préparations client/bêta sans perte des restrictions existantes. Aucun binaire créé.
- android-news-patch.py : syntaxe Python et insertion/contrôles de la passerelle vérifiés sur une source de test. Compilation Java et exécution de cette nouvelle passerelle sur Android restent à effectuer lors d’une prochaine génération autorisée.

## Sources de sélection

Les URL, dates et résumés sont conservés dans news-selection.json. Références de syndication : https://www.service-public.gouv.fr/P10008 ; https://www.economie.gouv.fr/rss ; https://www.ecologie.gouv.fr/flux-rss. Les liens source restent visibles dans les cartes.

Les modifications de la chaîne de compilation préparent les prochains contrôles uniquement. Tous les enregistrements GitHub de cette intégration portent [skip ci] afin de respecter l’arrêt demandé avant toute génération.
