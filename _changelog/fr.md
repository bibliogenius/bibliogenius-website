---
title: Changelog
meta_description: "Historique des versions de BiblioGenius : nouvelles fonctionnalités, corrections et améliorations."
hero_title: Changelog
hero_subtitle: Historique des versions et des changements
nav_home: Accueil
nav_story: Notre histoire
nav_docs: Documentation
nav_contribute: Contribuer
nav_blog: Blog
nav_changelog: Changelog
lang_label: Choisir la langue
lang_name: Français
footer_text: "BiblioGenius - Open Source, local, chiffré."
---

## 1.7.0 <small>17 décembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.6.0...v1.7.0" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.7.0" class="changelog-link">release</a>

- **Wi-Fi** : les appareils proches sur le même Wi-Fi ne peuvent plus parcourir votre catalogue avant de se connecter à vous, pour tout le monde, y compris les bibliothèques existantes. Le réglage « Montrer mon catalogue avant connexion » (Paramètres > Partage et réseau > Réseau local) le rouvre ; il est coupé par défaut et, activé, cette consultation n'est pas chiffrée
- **Connexions** : quand vous validez les demandes de connexion, une bibliothèque en attente ne reçoit plus votre catalogue avant votre accord. De l'autre côté, une bibliothèque qui n'a pas encore accepté votre demande l'indique, au lieu d'afficher une liste vide
- **Bibliothèques connectées** : leur catalogue se met à jour d'abord par le canal chiffré
- **Livres audio** : un raccourci vers le lecteur en haut de la fiche livre. La recherche trouve les enregistrements d'Audiocite (livres audio gratuits en français) via Internet Archive, les met en avant et affiche le nom de chaque langue dans cette langue
- **Sauvegardes** : restaurer une sauvegarde déconnecte d'abord l'appareil de votre compte, et l'application le dit. Une restauration par-dessus une bibliothèque connectée à un compte est refusée
- **Synchronisation entre vos appareils** : corrections
- **Linux** : dans le snap, l'appareil s'appelle « Linux »
- **Traductions** : textes de la restauration traduits en japonais, coréen et chinois

## 1.6.0 <small>13 décembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.5.1...v1.6.0" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.6.0" class="changelog-link">release</a>

- **Bibliothèque** : elle s'ouvre sur une vue d'ensemble, avec une rangée de couvertures par état (en cours, à lire, envies, prêtés, empruntés, lus, abandonnés, sans statut) et un lien « Voir les N livres » quand la rangée ne peut pas tout montrer. Cette vue remplace le réglage « Grouper par statut de lecture ». Le segment Activité, qui répétait les livres déjà listés, est retiré
- **Couvertures chiffrées** : les couvertures envoyées à l'annuaire sont chiffrées dès que tous vos contacts peuvent les lire, comme la liste de vos livres. Les textes de consentement, des réglages et de l'aide de l'annuaire le disent désormais
- **Demandes d'emprunt** : une demande passée par le serveur est scellée quand l'application du prêteur le permet, et le serveur ne voit plus quel livre est demandé. Une demande acceptée enregistre le prêt des deux côtés. Entre bibliothèques connectées, la demande passe par le prêt direct. Une demande illisible sur cet appareil s'affiche comme telle et peut être refusée, et un échec à l'acceptation est expliqué
- **Avis de mise à jour** : l'application demande une fois si elle peut vérifier les nouvelles versions. Si vous acceptez, elle consulte au plus une fois par jour un fichier public du site et affiche un bandeau qui ne bloque rien. Réglages > Avancé garde l'interrupteur et ajoute « Vérifier maintenant »
- **Signaler un problème** : le formulaire prépare un e-mail que vous relisez puis envoyez depuis votre messagerie, au lieu de passer par le serveur. Sans application de messagerie, l'adresse et le texte peuvent être copiés. « Nous contacter » profite du même repli
- **Rayons** : en rangeant une sélection, l'application propose les rayons récents et, depuis un rayon, ses sous-rayons. La liste « À ranger » reste en mode sélection après un rangement
- **Couvertures** : une couverture proche du format 2:3 est recadrée pour remplir le cadre, sans bandes vides chez vos contacts. Les couvertures dans des cadres larges, comme le taquin, sont plus nettes
- **Fiche livre** : modifier un livre emprunté ou prêté ne supprime plus l'exemplaire, et la disponibilité est masquée pour un livre non possédé. Les dates de lecture passent en bas du formulaire
- **Statuts d'inventaire** : quand ils sont activés, ils ne sont plus proposés comme statut de lecture, et les étapes de lecture (« Commencer », « Marquer comme lu ») sont masquées
- **Liste d'envies et annuaire** : les bibliothèques suivies apparaissent sous leur nom, même hors connexion, et non plus sous un identifiant. Les cartes de contact sont accessibles même avec l'annuaire désactivé
- **Vie privée** : la position de la bibliothèque n'est plus transmise sur le réseau local quand vous ne la partagez pas
- **Réseau** : les contacts existants ne sont plus annoncés comme nouveaux après un démarrage difficile
- **Scan** : les boutons de scan de l'accueil, de l'aide et du jeu du pendu ne plantent plus et gardent l'ISBN scanné
- **Démarrage** : l'application se lance sur iOS 27, et ne montre plus d'« erreur interne » au lancement sur macOS 14
- **Sites d'éditeurs** : ajout de Maelström reEvolution et Fluide Glacial, et de meilleurs résultats quand le titre du site diffère de celui de la notice (L'Échappée, Allary, Trédaniel)
- **Sécurité** : mise à jour de dépendances visées par des avis de sécurité

## 1.5.1 <small>1er décembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.5.0...v1.5.1" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.5.1" class="changelog-link">release</a>

- **Recherche par ISBN** : toutes les sources de notices sont interrogées en même temps, et la recherche aboutit plus vite. Quand un résumé arrive après l'enregistrement du livre, il complète la fiche : le formulaire d'ajout prévient que le résumé va suivre, la fiche du livre l'affiche à son arrivée avec la possibilité d'annuler, et le lecteur d'écran l'annonce. Seuls les champs restés vides sont remplis
- **Import de liste** : l'import attend toutes les sources pour chaque livre, pour ne plus perdre de champ en silence
- **Vue liste** : chaque livre affiche son éditeur, son année, son nombre de pages et le début de son résumé. Les couvertures trouvées sur le web s'affichent aussi sur les cartes de la liste et du tableau de bord
- **Statut de lecture** : une seule pastille, écrite en toutes lettres et lisible en mode clair comme en mode sombre, sur la liste et sur la fiche du livre. Dans l'affichage par statut, chaque section porte la pastille de son statut et le nombre de livres. Sur les couvertures, la pastille ne montre plus que l'icône
- **Filtre par statut** : la pastille du filtre indique le nombre de livres (« Tous (342) »), et chaque ligne de son menu dit combien de livres elle ouvrira
- **Éditeur** : le champ Éditeur propose les éditeurs déjà présents dans votre bibliothèque, et un toucher sur l'éditeur, dans la fiche d'un livre, ouvre la page de vos livres de cet éditeur
- **Séries et collections** : depuis un livre ouvert dans une série ou une collection, on passe au livre précédent ou suivant de cette série ou de cette collection
- **Fiche livre** : « Modifier » rejoint le menu ⋮ de la barre. Modifier un livre n'écrase plus un résumé, un éditeur ou une couverture arrivés pendant que le formulaire était ouvert. Un livre modifié depuis la page d'un auteur s'y affiche à jour au retour
- **Ajout de livre** : quand le livre scanné est déjà dans la bibliothèque, l'application propose d'en scanner un autre. Sur ordinateur, Entrée choisit la suggestion sélectionnée avec les flèches. Sur téléphone, le clavier met une majuscule au titre, à l'auteur et à l'éditeur
- **Couvertures** : la grille se prépare avant d'arriver à l'écran et les couvertures sont décodées à leur taille d'affichage, pour un défilement plus fluide. Une couverture remplacée à la même adresse est rafraîchie partout
- **Accueil** : sur une nouvelle installation, le bandeau Activité est désactivé par défaut et se réactive dans les réglages ; les installations existantes le gardent
- **Annuaire** : quand le partage de la ville est désactivé, le filtre sur votre ville est retiré et l'application ne cherche plus les bibliothèques de votre ville
- **Bibliothèques connectées** : une bibliothèque invitée apparaît sous son vrai nom et non plus sous « My Library », et un nouveau record à un jeu est transmis à vos contacts
- **Sites d'éditeurs** : ajout des éditions Dalva
- **Traductions** : le message « Aucun livre trouvé » de la grille de couvertures est traduit, et les textes d'âge de synchronisation sont corrigés en espagnol et en allemand

## 1.5.0 <small>26 novembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.4.1...v1.5.0" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.5.0" class="changelog-link">release</a>

- **Vie privée** : rien n'est envoyé au serveur BiblioGenius sans votre accord. Une fenêtre explique ce qui part et pourquoi avant toute inscription de l'appareil. Tant que vous n'avez pas accepté, l'application ne contacte pas le serveur, y compris pour les bibliothèques connectées
- **Désinscription** : un bouton, dans Réglages > Partage et réseau, retire l'appareil du serveur. L'application dit la vérité pendant et après le retrait, même si une étape échoue. Les échanges et les prêts avec vos contacts sur le même Wi-Fi continuent
- **Livres privés** : un livre passé en privé disparaît du catalogue gardé par vos contacts, sa couverture est retirée de l'annuaire, et il n'est plus compté dans le nombre de livres affiché publiquement
- **Fiche livre** : des boutons passent au livre précédent ou suivant. La couverture ne passe plus sous les boutons de la barre
- **Couvertures** : leur taille se règle sur un curseur, avec un aperçu. Les couvertures photographiées s'affichent de nouveau chez vos contacts en Wi-Fi
- **Ajout de livre** : le champ Titre rappelle le format « Titre : Sous-titre »
- **Sites d'éditeurs** : la recherche essaie chaque partie d'un titre coupé par un tiret ou un deux-points et trouve plus de livres
- **Bibliothèque** : revenir dans l'application garde votre place dans la liste au lieu de remonter en haut
- **Prêts et ventes** : le contact est nommé par son nom complet
- **Sauvegarde** : sur Mac, la sauvegarde complète s'écrit bien dans le dossier choisi
- **À proximité** : quand la découverte en Wi-Fi est désactivée, l'écran vide le dit
- **Android** : le Wi-Fi et l'écran en portrait ne sont plus exigés, l'application s'installe sur davantage d'appareils
- **Windows** : les raccourcis de l'installateur ouvrent bien l'application, et une version pour le Microsoft Store se prépare
- **Pendu** : le bouton d'indice répond sur écran tactile
- **Accessibilité** : les curseurs de taille sont nommés pour le lecteur d'écran, et la recherche d'une couverture web n'est annoncée qu'une fois

## 1.4.1 <small>19 novembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.4.0...v1.4.1" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.4.1" class="changelog-link">release</a>

- **Couvertures** : un bouton « Web », à l'ajout et à la modification d'un livre, récupère une couverture depuis une page web : collez l'adresse de la page du livre ou de l'image elle-même. L'image s'affiche d'abord en aperçu et ne remplace rien avant « Utiliser cette couverture ». « Image suivante » et « Image précédente » parcourent les autres images de la page, et une image où le livre est entouré de vide est recadrée sur le livre. Quand un site bloque les accès automatiques, l'application explique comment copier l'adresse de l'image
- **Site de l'éditeur** : la même fenêtre propose « Chercher sur » le site de l'éditeur du livre, parmi plus de 400 sites connus. La recherche ne part que sur votre toucher, l'application prévient que le site de l'éditeur verra le livre recherché, et elle affiche chaque étape pendant qu'elle cherche
- **Annuaire** : les couvertures trouvées après un import sont publiées sans redémarrer l'application
- **Notes de lecture** : une note peut tenir sur plusieurs lignes dès sa création. Les notes d'un livre s'exportent en texte brut ou en Markdown, à copier ou à partager, avec la page avant chaque note, et un appui long copie une seule note. Une note se supprime aussi depuis le menu (appui long ou clic droit), depuis sa fenêtre de modification ou avec le lecteur d'écran, et plus seulement en la faisant glisser
- **Assistants IA (MCP)** : désactiver « Assistants IA (MCP) » dans les réglages coupe désormais l'accès des assistants par MCP, et la configuration n'est plus distribuée ; en le réactivant, la configuration déjà copiée refonctionne telle quelle. Sur Mac, la configuration copiée depuis l'app installée depuis l'App Store démarre enfin, et un jeton refusé indique à l'assistant de recopier la configuration
- **Vie privée** : quand une bibliothèque connectée cherche ou parcourt votre catalogue, elle ne reçoit plus vos statuts et dates de lecture, vos évaluations, vos prix ni vos notes de catalogage, comme c'était déjà le cas pour la synchronisation du catalogue. Au démarrage, l'application respecte le réglage de partage de votre ville pour l'annuaire, et retire la ville déjà enregistrée quand ce réglage est désactivé
- **Sauvegarde** : restaurer un export du catalogue ne coupe plus les échanges avec vos bibliothèques connectées, et un livre emprunté retrouve le bon prêteur. L'export ne contient plus vos bibliothèques connectées : un fichier confié à quelqu'un d'autre n'emporte ni cette liste ni leur localisation
- **Bibliothèques connectées** : l'application vérifie quelle bibliothèque répond avant d'enregistrer son catalogue, son nom ou ses scores, et le classement garde les noms que vous connaissez
- **Suppression** : supprimer un livre, seul ou par lot, efface aussi ses exemplaires, ses prêts, ses notes et ses liens avec les étagères et les collections
- **Synchronisation** : sur une bibliothèque créée avec une ancienne version, une note de lecture ne bloque plus l'envoi des modifications suivantes

## 1.4.0 <small>11 novembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.3.0...v1.4.0" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.4.0" class="changelog-link">release</a>

- **Étagères** : l'onglet Étagères devient une grille de cartes, chacune à la couleur de son étagère et illustrée par un éventail de ses couvertures les plus récentes. Chaque étagère a désormais sa propre page, avec ses sous-étagères et ses livres. Le nombre affiché compte une seule fois un livre rangé à plusieurs endroits, sous-étagères comprises
- **Organiser les étagères** : un écran dédié permet de déplacer, renommer et supprimer les étagères, avec la possibilité d'annuler. Un nom déjà pris est refusé, sans tenir compte des majuscules. Une étagère peut garder l'ordre que vous donnez à ses livres à la main
- **À ranger** : une carte réunit les livres qui ne sont sur aucune étagère
- **Fiche livre** : le choix d'une étagère tient en un seul champ, qui propose d'abord les étagères utilisées récemment. Un nouveau genre est rangé au premier niveau
- **Bibliothèque** : les livres peuvent être triés par date d'ajout, récents ou anciens d'abord
- **Page d'accueil** : sur téléphone, chaque taille de couverture a son propre nombre de colonnes, jusqu'à six petites couvertures par rangée
- **Réglages** : les sections sont réparties en quatre groupes et chacune s'ouvre sur sa propre page, pour qu'un réglage n'existe qu'à un seul endroit
- **Prêts** : un livre sans ISBN peut être prêté à une bibliothèque connectée, et l'état de son prêt est suivi. Annuler une demande de prêt prévient désormais le prêteur
- **Bibliothèques connectées** : parcourir un grand catalogue ne fige plus l'application, et la réponse d'un grand catalogue à distance n'est plus perdue. Les messages destinés à une bibliothèque hors ligne sont gardés jusqu'à son retour. Supprimer un contact met fin au lien des deux côtés
- **Import** : la colonne des auteurs d'un export Libib est lue, et l'application demande confirmation avant d'importer des livres sans auteur. Un identifiant de source placé dans la colonne ISBN n'est plus pris pour un ISBN
- **Livres sans ISBN** : un livre sans ISBN ne reprend plus la couverture, l'auteur ou les informations d'un autre livre
- **Réinitialisation** : une réinitialisation complète reste sur cet appareil, déconnecte l'appareil et ferme l'application. Une réinitialisation partielle est précédée d'un avertissement, et elle est refusée si elle risquait d'effacer des livres sur vos autres appareils
- **Lecteurs** : après l'ajout d'un lecteur, l'application indique de qui sont les lectures affichées
- **Ordinateur** : le pavé tactile fait défiler tous les écrans
- **Jeu de mémoire** : une paire dont la couverture ne s'affiche pas n'est plus distribuée
- **Pages d'erreur** : les deux pages d'erreur proposent le formulaire de signalement de bug
- **Traductions** : le japonais, le coréen et le chinois retrouvent toutes les chaînes de l'anglais, et plusieurs dialogues d'import et de restauration sont traduits dans toutes les langues

## 1.3.0 <small>23 octobre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.2.3...v1.3.0" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.3.0" class="changelog-link">release</a>

- **Photos de couverture** : sur iPhone et Android, prendre une couverture en photo ouvre le scanner de documents du système, qui trouve les bords du livre, recadre et redresse l'image ; vous pouvez toujours déplacer les coins à la main. Le réglage « Recadrage automatique des couvertures » (Réglages > Modules > Avancé) ramène l'appareil photo classique. Sur Android, le scanner vient des services Google Play : l'application propose l'appareil photo classique avant son premier téléchargement, et le garde sur un téléphone sans services Google
- **Page d'accueil** : un nouveau bloc dans Réglages > Thème réunit la taille des couvertures (petite, moyenne ou grande), le regroupement par statut de lecture (En cours, À lire, Lu, puis les autres livres, deux rangées chacun avec un lien vers la liste complète) et le bandeau du haut, déplacé depuis Modules. Les regroupements par statut et par collection s'excluent : activer l'un désactive l'autre
- **Recherche** : la recherche de livres ignore les accents et les lettres particulières : « rene b » trouve « René Barjavel », y compris dans le catalogue d'une bibliothèque de l'annuaire
- **Annuaire** : quand votre bibliothèque n'est pas listée ou demande une approbation, la copie de votre catalogue que le serveur garde pour vos abonnés est désormais chiffrée dès que tous utilisent la version 1.3.0, et le serveur ne peut plus la lire. Une bibliothèque visible sans approbation reste lisible par le serveur, comme les photos de couverture dans tous les cas, et les réglages de l'annuaire le disent. Quitter l'annuaire ou exiger une approbation met cette copie à jour aussitôt, et une bibliothèque publiée garde sa visibilité et ses abonnés après une reconnexion au serveur
- **Bibliothèques connectées** : une bibliothèque qui a changé de clés, après une réinstallation par exemple, est signalée avec la marche à suivre (la retirer puis la scanner de nouveau), au lieu d'un simple échec de synchronisation. Une autre bibliothèque qui répond à la même adresse sur le réseau local ne peut plus prendre la place d'une bibliothèque de confiance
- **Lecteurs** : sur un appareil qui vient de rejoindre le compte, les lecteurs apparaissent sans redémarrer l'application, même quand une synchronisation échoue
- **Fiche livre** : un auteur saisi est gardé même sans toucher le bouton +
- **Tableau de bord** : la section des livres à lire affiche leur nombre dans son en-tête
- **Aide** : les cartes de l'écran d'aide ont toutes la même taille et sont lues correctement par les lecteurs d'écran
- **Journaux** : les journaux de diagnostic ne contiennent plus de jetons, de secrets d'appairage ni de contenu d'invitation

## 1.2.3 <small>13 octobre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.2.2...v1.2.3" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.2.3" class="changelog-link">release</a>

- **Ranger plusieurs livres** : la liste des livres a un mode sélection (appui long, ou bouton de la barre de filtres) pour ranger d'un coup une pile de livres sur des étagères et dans des collections ; une collection propose aussi d'ajouter tous ses livres ailleurs, et vous pouvez choisir de les retirer de leur étagère ou collection d'origine
- **Emprunts** : « Je l'ai emprunté » propose vos bibliothèques connectées, vos contacts, un nouveau contact créé sur place ou un lieu saisi librement (une médiathèque, par exemple), puis une date de retour facultative ; il s'ouvre même sans aucun contact, et la fiche du livre indique de qui vous l'avez emprunté
- **Lecteurs** : la mention « Souhaité par » n'apparaît plus quand le compte n'a qu'un seul lecteur, où elle n'apprenait rien
- **Erreurs** : quand l'enregistrement d'un livre échoue, le message en donne la cause au lieu d'un simple code d'erreur

## 1.2.2 <small>3 octobre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.2.1...v1.2.2" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.2.2" class="changelog-link">release</a>

- **Import de fichier** : un import CSV ou Excel garde désormais le statut de lecture, la note et les dates de lecture, au lieu de tout ranger en « À lire » sans note. Les exports Babelio et Goodreads sont reconnus, les auteurs Babelio retrouvent l'ordre prénom puis nom, et un fichier qui n'est pas en UTF-8 est lu correctement
- **Importer mes lectures** : dans la section Lecteurs, une fois votre lecteur choisi, vous pouvez reprendre vos lectures depuis l'export de catalogue d'une autre bibliothèque. Les livres déjà présents reçoivent votre statut, vos dates et votre note, les autres sont ajoutés, rien n'est effacé, et un résumé signale les livres ambigus plutôt que de deviner
- **Notes** : un livre créé avec une note la garde, même sur un appareil sans lecteur choisi

## 1.2.1 <small>3 octobre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.2.0...v1.2.1" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.2.1" class="changelog-link">release</a>

- **Lecteurs** : plusieurs personnes qui partagent une bibliothèque avec le compte chiffré gardent chacune leurs statuts de lecture, leurs dates et leurs notes ; le catalogue, les exemplaires, les prêts et la liste de souhaits restent communs. La nouvelle section Lecteurs de l'écran du compte permet de créer son lecteur, de choisir qui lit sur cet appareil, de le renommer, de le supprimer après confirmation ou de revenir à la vue commune. Tant qu'aucun lecteur n'est choisi, rien ne change, et tous les appareils du compte doivent être à jour avant de s'en servir
- **Souhaits** : la fiche d'un livre indique quels lecteurs le souhaitent, pratique pour un cadeau, et la liste de souhaits peut se limiter aux souhaits d'un lecteur. Le statut d'un lecteur n'est plus masqué par le souhait d'un autre
- **Écran du compte** : appareils et lecteurs ne se confondent plus, chaque section dit ce qu'elle contient
- **Import** : un ISBN noyé dans une cellule (« ISBN-10: 3518368540 », ou suivi d'un prix) est retrouvé, seulement si sa clé de contrôle est valide
- **Appairage** : mettre fin à un appairage retire aussi l'accès de l'autre bibliothèque à votre catalogue par l'annuaire
- **Compte chiffré** : un appareil resté sur une version plus ancienne ne compte plus en échec les données qu'il ne connaît pas encore, et les récupère une fois mis à jour

## 1.2.0 <small>29 septembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.13...v1.2.0" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.2.0" class="changelog-link">release</a>

- **Mes coordonnées** : vos coordonnées ont maintenant leur propre section en tête des réglages, sans avoir à activer l'annuaire. Vous choisissez qui les reçoit, vos bibliothèques appairées, vos abonnés de l'annuaire ou les deux, et décocher une case les retire aux bibliothèques concernées. L'application vous propose de les remplir au moment où elles servent : quand un appairage est accepté, et quand vous demandez un emprunt
- **Inviter** : un seul écran « Mon invitation » réunit le code QR et le lien à partager, avec les boutons Copier et Envoyer toujours visibles ; la feuille « Ajouter une connexion » est réorganisée autour des bibliothèques et des contacts, et un lien vers une connexion en attente ouvre le bon onglet
- **Appairage** : un bandeau de demande en attente disparaît une fois la demande acceptée ou refusée, au lieu de rester affiché
- **Accessibilité** : les lecteurs d'écran annoncent le rôle de chaque élément du parcours principal (cartes de livres, filtres, note), ne lisent plus deux fois les livres qui ont une couverture et nomment onze boutons jusque-là muets, dont celui qui retire un livre d'un lot scanné ; les contrastes atteignent le niveau AA du WCAG quelle que soit la couleur d'accent

## 1.1.13 <small>22 septembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.12...v1.1.13" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.13" class="changelog-link">release</a>

- **Nombre de pages** : un livre scanné, importé ou choisi parmi les suggestions récupère enfin son nombre de pages, qui se perdait en route quelle que soit la source
- **Ajout de livre** : choisir une suggestion ouvre le carrousel des éditions sur celle que vous avez cliquée, au lieu de la première ; une suggestion venue d'Inventaire apporte l'année et le nombre de pages de l'édition, et n'enregistre plus sa description d'une ligne comme résumé
- **Recherche par ISBN** : les notices du SUDOC donnent de nouveau leur résumé et leur nombre de pages, et Open Library, muet depuis la mi-septembre à la suite d'un changement de son service, répond de nouveau

## 1.1.12 <small>18 septembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.11...v1.1.12" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.12" class="changelog-link">release</a>

- **Étagères** : la grille se met à jour dès qu'un livre change d'étagère, sans revenir en arrière ; supprimer une étagère la retire aussi de tous ses livres, en une seule opération, au lieu de la laisser réapparaître comme une étagère fantôme impossible à effacer ; une étagère parente annonce ses sous-étagères et donne accès à l'ensemble de ses livres
- **Appairage** : ré-appairer un contact déjà connu met à jour son adresse et son canal de messages ; deux bibliothèques qui se succèdent sur la même adresse ne sont plus confondues, et les confirmations de prêt ne se perdent plus en route
- **Import** : les livres importés depuis un fichier sur un appareil tout neuf apparaissaient comme non prêtables ; ils sont réparés automatiquement et les nouveaux imports ne reproduisent plus le problème

## 1.1.11 <small>16 septembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.10...v1.1.11" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.11" class="changelog-link">release</a>

- **Ajout par scan** : une fois le livre identifié par son ISBN, corriger le titre ne propose plus d'autres éditions ; choisir l'une d'elles remplaçait l'ISBN scanné, l'éditeur, l'année et la couverture
- **Notice** : quand une édition réunit plusieurs œuvres (« Lettres à un jeune poète, suivies de… »), c'est bien la première qui donne son titre au livre, au lieu de la dernière
- **Sauvegarde** : la sauvegarde complète aboutit de nouveau sur iPhone ; un réglage qu'une restauration ne sait pas réappliquer est désormais signalé au lieu d'être ignoré en silence
- **Réglages** : sur iOS, ouvrir l'import depuis la recherche des réglages ne laisse plus le clavier bloqué à l'écran
- **Fiche livre** : les bandeaux « Chercher par titre » disparaissent d'eux-mêmes au lieu de suivre le lecteur d'écran en écran et de retenir les messages suivants
- **Célébrations** : fermer une animation d'un geste ne laissait plus l'écran répondre ; corrigé

## 1.1.10 <small>11 septembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.9...v1.1.10" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.10" class="changelog-link">release</a>

- **Changer de phrase secrète** : depuis l'espace compte, un appareil connecté peut choisir une nouvelle phrase secrète sans avoir à saisir l'ancienne ; vos données ne sont pas rechiffrées, et les autres appareils du compte restent connectés
- **Chez les autres membres** : un bouton « Je l'ai lu » enregistre en un geste la lecture d'un livre qui n'est pas à vous, et chaque livre affiché indique si votre bibliothèque le possède, l'a lu ou le souhaite déjà, pour ne pas emprunter ce que vous avez sous la main
- **Possession** : quand un livre que vous ne possédez pas change de statut, l'application demande s'il est entré dans votre bibliothèque plutôt que de deviner ; la recherche dans votre bibliothèque par les autres membres ne renvoie plus vos souhaits ni vos emprunts
- **Compléter ma bibliothèque** : la vue d'ensemble compte désormais les livres sans auteur
- **Phrase secrète** : l'indicateur de robustesse n'affiche plus « très faible » sur un champ encore vide
- **Journal des opérations** : lisible sur téléphone, avec un bouton de retour et des identifiants courts ; son filtre par type fonctionne aussi sur les bibliothèques les plus anciennes
- **Réglages** : le choix du style de navigation n'apparaît plus sur ordinateur et tablette, où il n'avait aucun effet
- **Serveur autonome** : démarrage durci (port réservé jusqu'au lancement, écriture atomique du fichier de port, refus des configurations invalides au lieu d'un plantage)

## 1.1.9 <small>3 septembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.8-beta.0...v1.1.9" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.9" class="changelog-link">release</a>

- **Réparer une bibliothèque importée sans ISBN** : si vos livres sont arrivés sans ISBN, reprenez le même fichier depuis l'écran « Compléter ma bibliothèque » : chaque livre est retrouvé par son titre, son auteur et son année, et récupère son ISBN, son éditeur et son année de publication. Aucun livre n'est créé, aucune valeur existante n'est remplacée, les lignes ambiguës sont listées plutôt que devinées, et toute la complétion s'annule d'un geste
- **Import** : les colonnes nommées `EAN`, les fichiers séparés par des points-virgules, les ISBN transformés en notation scientifique par un tableur et les titres tenant sur plusieurs lignes sont maintenant lus correctement ; quand aucune colonne ISBN n'est reconnue, vous pouvez la désigner vous-même au lieu de perdre vos ISBN sans le savoir
- **Prêts** : un nom de destinataire trop long ne déborde plus de la liste

## 1.1.8 <small>1er septembre 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.7-beta.1...v1.1.8-beta.0" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.8-beta.0" class="changelog-link">release</a>

- **Fiche livre** : la page est réorganisée autour d'une action principale mise en avant, les actions d'administration passent dans le menu de la barre du haut, un résumé trop long se replie au lieu de repousser les notes et les suggestions hors de l'écran, et un livre supprimé répond au lieu de tourner indéfiniment
- **Emprunter ou acheter** : une seule feuille remplace trois cartes qui disparaissaient dès qu'elles n'avaient rien à dire, si bien qu'un réseau vide et une fonction absente se ressemblaient ; elle s'ouvre toujours et sait dire que personne ne possède le livre
- **Compléter ma bibliothèque** : une campagne peut se limiter à un seul champ manquant, les compteurs annoncent exactement ce qui sera traité, et l'écran a été repris (cibles tactiles, états vides illustrés, mise en page)
- **Collections** : une collection se renomme depuis sa page comme depuis la liste, où l'appui long n'efface plus directement mais propose les deux actions
- **Tableau de bord** : une section « Récemment terminés » s'ajoute au-dessus des ajouts récents
- **Restauration** : quand une sauvegarde est refusée, le message dit pourquoi, au lieu du même « échec de lecture du fichier » pour un fichier illisible et pour un export trop ancien
- **Emprunts** : un livre dont l'ISBN était enregistré avec des tirets est de nouveau retrouvé dans les catalogues des bibliothèques connectées

## 1.1.7 <small>29 août 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.6-beta.3...v1.1.7-beta.1" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.7-beta.1" class="changelog-link">release</a>

- **Doublons** : un écran de fusion répare une bibliothèque qui a rejoint un compte depuis un appareil possédant déjà ses propres livres ; il montre ce qui sera fusionné avant d'agir, et il s'ouvre aussi depuis les réglages, donc après une restauration et pas seulement après une synchronisation
- **Phrase secrète** : un indicateur de robustesse commun à la création de compte et à l'export chiffré, avec le même seuil minimal des deux côtés, et des conseils affichés dans votre langue ; l'avertissement avant de rejoindre un compte arrive maintenant avant la phrase secrète, et non après la synchronisation
- **Réseau** : après une mise en veille, l'application vérifie que son serveur répond vraiment au lieu de le supposer, ce qui provoquait une trentaine de secondes d'échecs ; et l'alerte de port occupé ne se déclenche plus quand le port est tenu par l'application elle-même
- **Import d'une liste partagée** : les accents ne sont plus doublés à la lecture du fichier, et les libellés de l'écran sont traduits

## 1.1.6 <small>28 août 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.5-beta.0...v1.1.6-beta.3" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.6-beta.3" class="changelog-link">release</a>

- **Livres souhaités** : sous la carte d'emprunt, un livre que vous cherchez propose le catalogue de votre médiathèque et des librairies indépendantes, configurables depuis la carte ou depuis les réglages ; ce sont de simples liens sortants, aucune donnée ne quitte l'appareil, et les préréglages libraire et bibliothécaire les désactivent
- **Statut de lecture** : « Abandonné » devient enfin sélectionnable, alors que l'application le stockait, le colorait dans les graphiques et l'exportait sans jamais l'offrir ; un livre qui portait ce statut par un autre chemin le perdait au prochain enregistrement
- **Fiche livre** : la carte « Ma bibliothèque » est rétablie, et un livre disponible dans une bibliothèque connectée porte une action explicite
- **Couvertures** : quand une recherche n'aboutit pas, le message tient en une phrase au lieu d'énumérer des sources sur lesquelles vous ne pouvez rien, et il ne vous suit plus d'un écran à l'autre ; par ailleurs, un livre sans couverture n'est plus redemandé à toutes les sources à chaque démarrage
- **Partager une liste** : le partage fonctionne de nouveau sur iPhone et iPad, où le bouton restait sans effet
- **Traductions** : vingt libellés manquaient dans six des huit langues livrées et retombaient en anglais ; le compteur d'étagères affichait un symbole au lieu d'un nombre en espagnol et en allemand
- **Interface** : sur mobile, le titre d'une page ne disparaît plus derrière le logo

## 1.1.5 <small>26 août 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.4-beta.2...v1.1.5-beta.0" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.5-beta.0" class="changelog-link">release</a>

- **Couvertures** : un livre sans couverture peut en chercher une depuis sa fiche, avec le même moteur que la recherche d'ajout ; une couverture prise en photo ne se perd plus au redémarrage ; et l'envoi vers le compte chiffré ne signale plus un échec quand il n'y a simplement rien à envoyer
- **Suggestions** : les sélections toutes prêtes s'ouvrent en éventail avec une ligne « voir tout », la liste se met à jour dès que votre bibliothèque change, et une source momentanément indisponible n'est plus réinterrogée à chaque écran
- **Statut de lecture** : « Aucun statut » redevient un choix réel, alors qu'il était proposé partout mais refusé à l'enregistrement
- **Dates de lecture** : une date saisie par erreur peut enfin être effacée depuis la fiche d'édition
- **Année de publication** : l'année renvoyée par une recherche n'est plus déformée, quelle que soit la source interrogée
- **Notes** : la note s'affiche avec le séparateur décimal de votre langue, son libellé est traduit, et l'étoile ne chevauche plus le nombre de pages sur les écrans étroits
- **Bibliothèque** : la liste ne clignote plus après la modification d'un livre
- **Interface** : sur la page d'édition d'un livre, le bouton de menu inactif laisse place à un retour, et les accents manquants des textes français sont rétablis

## 1.1.4 <small>24 août 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.3-beta.2...v1.1.4-beta.1" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.4-beta.1" class="changelog-link">release</a>

- **Suggestions de lecture** : un moteur local propose des livres à partir de ce que votre bibliothèque contient déjà, sur le tableau de bord, sur la fiche d'un livre, au moment où vous en terminez un, et dans un écran dédié ; chaque carte dit pourquoi elle est là, et « Ça ne m'intéresse pas » l'écarte partout d'un geste
- **Onglet « À découvrir »** : en haut de la bibliothèque, un bandeau partage sa place entre votre activité récente et les suggestions, sans jamais basculer tout seul, et une action de la barre du haut ouvre la liste complète
- **Compléter une série, compléter un auteur** : le tome manquant d'une série que vous possédez et les livres d'un auteur que vous lisez déjà sont retrouvés par une recherche anonyme, et proposés avec leur raison en clair
- **Page d'un auteur** : le nom de l'auteur s'ouvre désormais sur ses livres présents dans votre bibliothèque, puis sur ceux qui n'y sont pas
- **Emprunter plutôt qu'acheter** : dans l'aperçu d'un livre suggéré, les bibliothèques de votre réseau qui le possèdent sont listées, et la demande d'emprunt part de là
- **Favoris** : un marque-page étoile sur la fiche du livre, une collection Favoris qui se remplit toute seule, et un poids double dans les suggestions ; une collection que vous teniez déjà à la main peut être adoptée telle quelle
- **Possession** : un filtre « Possession » sépare enfin ce que vous avez de ce que vous cherchez, la recherche couvre tout le catalogue quel que soit le filtre en cours, les livres non possédés portent partout le même repère, et les compteurs d'étagères comme les statistiques s'accordent avec ce qu'ils affichent
- **Partager une liste** : une collection s'envoie par fichier ou par copier-coller, avec un récapitulatif de ce qui part ; à la réception, un aperçu montre la liste et son expéditeur, et rien n'entre dans la bibliothèque avant confirmation
- **Sélections toutes prêtes** : les listes relues qui recoupent votre bibliothèque vous sont proposées avec leurs livres en commun, une carte se déplie sur la liste complète avec ses notes, la catégorie « Rentrée des classes » couvre CM1-CM2, la 6e et la 5e, et le corpus a été relu (cinq ISBN corrigés, seize notes remises à l'endroit)
- **Carte de contact** : e-mail, téléphone et précisions se saisissent dans un formulaire, ne partent chiffrés qu'aux bibliothèques que vous avez acceptées, et une action « Contacter » ouvre un message déjà écrit depuis un livre ou depuis la page d'une bibliothèque
- **Export** : le catalogue s'exporte en CSV lisible dans un tableur, avec la date et la minute dans le nom du fichier
- **Vie privée** : un aperçu montre votre bibliothèque telle qu'une autre bibliothèque la reçoit, et votre ville devient une préférence locale, publiée seulement si vous choisissez de la partager
- **Annuaire** : le catalogue d'une bibliothèque reste consultable un an après la dernière connexion de son propriétaire, au lieu de disparaître au bout d'une semaine
- **Import** : un livre déjà complet n'est plus renvoyé vers une recherche de métadonnées, et une valeur de notice qui contenait un séparateur n'est plus tronquée
- **Interface** : les actions des messages de confirmation redeviennent lisibles sur leur propre fond, les cartes de livres similaires s'alignent, et l'espacement des icônes de l'en-tête est corrigé

## 1.1.3 <small>19 août 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.2-beta.5...v1.1.3-beta.2" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.3-beta.2" class="changelog-link">release</a>

- **Liste d'envies** : les livres que vous recherchez sont repérés dans les catalogues des bibliothèques connectées, avec une demande d'emprunt directe depuis la fiche du livre, et vos propres livres signalent discrètement qui les recherche
- **Couvertures** : fin du re-téléchargement périodique qui faisait disparaître les couvertures toutes les trois heures, et récupération de l'espace de cache qui fuyait
- **Prêts** : les listes de prêts et d'emprunts s'affichent du plus récent au plus ancien, et une proposition de prêt émise par le prêteur est désormais notifiée comme une proposition, et non comme une demande
- **Interface** : des cartes de la liste d'envies, badges et jalons de lecture masqués par un blocage silencieux au démarrage s'affichent de nouveau, correction de la barre de défilement de la bibliothèque sur ordinateur, et retour de l'avatar généré sur les cartes des bibliothèques
- **Données** : assainissement automatique des catalogues des contacts en cache (identifiants distants corrigés, doublons hérités supprimés)

## 1.1.2 <small>21 juillet 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.1-beta.1...v1.1.2-beta.5" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.2-beta.5" class="changelog-link">release</a>

- **Séries** : frise de lecture sur la fiche livre, où les tomes d'une série s'affichent dans l'ordre, les volumes non lus estompés et ceux que vous ne possédez pas signalés ; l'ordre se règle par glisser-déposer ou en saisissant le numéro de tome, depuis la fiche livre comme depuis la collection
- **Genres** : liste fermée de genres proposée à la saisie d'un livre, rangés comme des étagères sous un parent « Genre », avec le même filtrage, le même renommage et la même synchronisation que vos autres étagères
- **Bibliothèque** : les livres lus mais non possédés, gardés après un prêt terminé, réapparaissent dans les filtres avec un badge dédié, et leur suppression est proposée après un retour au lieu d'être silencieuse
- **Prêts** : l'état de prêt ne se confond plus avec le statut de lecture (deux pastilles distinctes), une demande d'emprunt qui n'a pas pu partir affiche un échec d'envoi au lieu de rester en attente indéfiniment, et un retour que le prêteur n'a jamais reçu déclenche un avertissement au lieu d'un faux succès
- **Emprunts à un contact** : ils apparaissent désormais dans la liste des livres empruntés et dans son compteur, avec l'identité du prêteur enregistrée durablement
- **Réseau** : les contacts appairés se suivent automatiquement pour que leur catalogue reste consultable quand ils sont hors ligne, l'écran d'un contact explique pourquoi un catalogue est indisponible (approbation requise, cache expiré) au lieu d'afficher une liste vide, et les livres affichés ne s'effacent plus une seconde après le chargement
- **Bibliothèques connues** : les contacts appairés depuis un autre appareil de votre compte sont désormais listés à part, avec la marche à suivre pour les réappairer sur cet appareil
- **Assistants IA (MCP)** : nouveau contrat d'outils en lecture seule sur votre bibliothèque, servi par l'application en cours d'exécution, protégé par un jeton et limité à votre vue de propriétaire
- **Sécurité** : l'API propriétaire n'est plus joignable depuis le réseau local, les échanges de prêt non chiffrés authentifient l'expéditeur, et les catalogues partagés ne laissent plus fuiter les livres que vous ne possédez pas
- **Collections** : l'onglet ne se bloque plus sur une date d'ajout invalide venue d'un contact ou d'une ancienne sauvegarde
- **Compte chiffré** : reconnexion automatique quand le hub expire la session
- **Réseau local** : avertissement au démarrage quand le port habituel de l'application est déjà occupé, vos contacts pouvant alors joindre un autre service à sa place
- **Bureau** : les paquets Windows et l'AppImage Linux embarquent désormais le moteur de synchronisation, comme sur macOS
- **Interface** : espacement des icônes de l'en-tête corrigé sur ordinateur et champ de recherche plus lisible

## 1.1.1 <small>3 juillet 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.1.0...v1.1.1-beta.1" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.1-beta.1" class="changelog-link">release</a>

- **Réseau** : le catalogue en cache d'un contact en ligne n'est plus perdu lors du rafraîchissement de l'annuaire

## 1.1.0 <small>3 juillet 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.0.2...v1.1.0" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.1.0" class="changelog-link">release</a>

- **Compte chiffré** : le compte devient le pilier sauvegarde et récupération de votre bibliothèque, avec une section Compte repensée dans les réglages, des explications guidées et un partage d'invitation
- **Multi-appareils (fondations)** : moteur de synchronisation de la bibliothèque entre les appareils d'un même compte (fusion cr-sqlite, registre d'appareils signé, enrôlement par QR code, retrait d'un appareil, déclenchement automatique, transport chiffré des couvertures personnalisées, ADR-046) ; livré désactivé dans cette version, activation prévue prochainement
- **Identifiants pérennes** : les livres, contacts, étagères, exemplaires et prêts passent sur des identifiants universels (UUID), avec une migration validée sur des copies de bibliothèques réelles et des garde-fous d'intégrité
- **Restauration** : choix explicite de l'identité de bibliothèque lors d'une restauration sur un autre appareil
- **Réseau** : reconnexion plus rapide des contacts en local après une coupure, catalogues des contacts lisibles entre versions différentes de l'app, rafraîchissement du catalogue en ligne calé sur la forme canonique ISBN-13
- **Exemplaires** : auto-réparation d'un identifiant de bibliothèque périmé qui pouvait faire échouer la création d'exemplaires
- **Réglages** : retrait du mot de passe local de l'application, redondant avec la phrase secrète du compte chiffré
- **Jeux** : sélecteur de difficulté du memory repensé avec des cartes colorées dépliables
- **Interface** : marges latérales harmonisées sur grand écran, en-tête et fiche livre affinés
- **Langues** : catalogues chinois, japonais et coréen complétés à 100 %

## 1.0.2 <small>24 juin 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.0.1-beta.3...v1.0.2" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.0.2" class="changelog-link">release</a>

- **Scan QR sur macOS** : caméra du scanner corrigée pour l'appairage et l'ajout de contacts
- **Identité macOS** : correction d'un cas où l'identité de votre bibliothèque pouvait se désynchroniser sur Mac et rompre les connexions avec vos pairs
- **Recherche** : message clair sur le quota Google Books, et vos sources de recherche préférées sont désormais conservées
- **Statistiques** : classement des auteurs plus lisible sur mobile
- **Tableau de bord** : les contacts connectés sont désormais comptés dans la statistique Contacts
- **Réglages** : écran de partage en ligne plus clair, champ de contact corrigé, retrait d'un compteur de bibliothèques trompeur
- **Réseau** : l'écran de chargement des contacts défile correctement en mode paysage
- **Activité** : icône de la section affichée dans la bannière d'activité
- **Thème** : barre supérieure aux couleurs de la marque, plus lumineuse
- **Couvertures iOS** : les photos de couverture ajoutées manuellement ne disparaissent plus après une mise à jour de l'app
- **Compléter ma bibliothèque** : sélection par lots, avec pourcentage en direct et progression par lot
- **Sauvegarde** : redémarrage systématique de l'app après une restauration avec retour arrière
- **Appareils liés** : retrait de l'ancien appairage direct entre appareils, remplacé à terme par la synchronisation par compte
- **Réglages** : tuiles d'accès rapide en pleine largeur sur mobile

## 1.0.1 <small>18 juin 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v1.0.0-beta.9...v1.0.1-beta.3" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.0.1-beta.3" class="changelog-link">release</a>

- **Compléter ma bibliothèque** : nouvel écran et carte sur le tableau de bord pour remplir en une fois les données manquantes de vos livres (résumé, éditeur, pages, couverture)
- **Réglages** : réorganisation plus claire et orientée usage, réglages plus faciles à trouver via la recherche
- **Appairage** : messages d'erreur plus clairs, vérification que l'autre appareil est joignable, écran qui reste allumé pendant l'opération, appairage par QR code
- **Réseau** : catalogues de vos contacts plus à jour et plus fiables, avec un retour de synchronisation honnête
- **Appareils liés** : fonctionnement clarifié dans l'interface
- **Recherche** : les résumés tiennent compte de vos langues de lecture
- **Statistiques** : blocs plus lisibles et mieux adaptés au mobile
- **Tableau de bord** : nouvelle section « Pour aller plus loin »
- **Nettoyage** : retrait d'un ancien écran d'import devenu inutile

## 1.0.0 <small>4 mai 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.9.2-beta.3...v1.0.0-beta.1" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v1.0.0-beta.1" class="changelog-link">release</a>

- **Sauvegarde locale (ADR-037)** : nouveau format `.bgbackup` chiffré, assistant de restauration avec carte de rollback, planificateur de sauvegarde automatique avec carte d'état, garde-fous bloquant toutes les sorties après une restauration réussie, teaser de sauvegarde complète, traductions FR/EN/DE/ES
- **Réglages** : sauvegarde promue au niveau racine, aplatissement de la section Contenu, suppression de l'accordéon Système, intégration de l'annuaire dans la section appropriée
- **Réseau** : les demandes d'abonnement entrantes s'affichent même quand l'annuaire est désactivé
- **Robustesse** : écran d'erreur de production sobre en remplacement du red screen de dev
- **Permissions iOS** : description d'utilisation du micro corrigée, chaînes de permissions localisées, périmètre clarifié pour `NSPhotoLibraryUsageDescription`
- **Permissions Android** : déclaration de `RECORD_AUDIO` et de la requête `RecognitionService` pour la dictée vocale

## 0.9.2 <small>29 avril 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.9.1-beta.4...v0.9.2-beta.3" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v0.9.2-beta.3" class="changelog-link">release</a>

- **Partage de ville (ADR-035 Phase 1+2)** : sélecteur de ville, synchronisation, affichage et filtre annuaire par puce/bouton, hydratation au démarrage, sémantique d'accessibilité sur les puces tap-to-filter
- **CityRepository durci** : validation, isolate, cache LRU, consommation des enregistrements enrichis (admin1 + admin2) issus de l'ADR-036
- **Annuaire V1** : bannière de mise en avant des bibliothèques de la même ville
- **Prêts** : module scindé en deux bascules indépendantes (prêter / emprunter), sous-onglets Reçues/Envoyées indépendants par module, prêt désactivé par défaut sur le preset libraire
- **Récupération d'identité E2EE** : dialog de récupération au lieu d'une rupture silencieuse avec les pairs, liste des pairs et appareils à re-appairer après un wipe
- **Carrousel d'activité** : plafond relevé à 20 items, complétés par les derniers livres ajoutés
- **Recherche** : bascule Google Books persistante, garde-fous UX en l'absence de clé API, clé i18n générique `search` ajoutée
- **Annuaire hub** : auto-configuration du relais et cache négatif sur 404
- **Profil** : suppression de `profileType` et `simplifiedMode` au profit d'un pilotage par mode
- **Collections** : navigation null-safe depuis la fiche livre, rafraîchissement automatique de la liste
- **Stabilité** : badge d'exemplaire rafraîchi sur la fiche livre au retour de la gestion d'exemplaires, validation de la composition IME avant lecture du contrôleur auteur dans les formulaires
- **i18n** : 22 chaînes manquantes traduites en espagnol et allemand, déduplication de la clé `badge_new` sur fr/en/es/de
- **Hub** : push automatique du pays de localisation lors du changement dans les réglages

## 0.9.1 <small>25 avril 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.9.0-beta.6...v0.9.1-beta.4" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v0.9.1-beta.4" class="changelog-link">release</a>

- **Découverte internationale v1.0** : refonte complète des listes curées en préparation de l'international
- **Carrousel "Activité"** : rebaptisé depuis "derniers ajouts", tri orienté lecture, badge "nouveau" masqué quand un statut est déjà affiché, propagation ES/DE
- **Bibliothèque** : tri persistant dans une pilule unique avec popup (auteurs vides en bas), regroupement par collections piloté depuis les réglages, barre de progression corrigée
- **Fiche pair** : feuille de livre pair draggable avec en-tête épinglé et CTA d'emprunt fixe
- **Couvertures** : isolation du cache pair avec plafond utilisateur, badge d'avertissement quand l'upload hub est en attente, unification de la résolution d'URL via `CoverUrlResolver`
- **Prêts (ADR-034)** : métadonnées typées, helper d'extraction de lecteur, lecture corrigée du payload `/api/copies/borrowed`
- **Statistiques** : prise en compte des livres lus sans date de fin, correction des cartes prêts et pages-lues bloquées à 0
- **Détail livre** : suppression bloquée sur prêt actif, préservation `addedAt`/`hubCoverUploadFailedAt`, coercition `DateTime` &rarr; ISO en FFI
- **Réseau** : badge connexion obsolète sur les cartes de pairs (ADR-032)
- **Collections** : option de supprimer les livres associés lors de la suppression d'une collection
- **i18n** : "Gamification" renommé "Accomplissements" (FR), chaînes carrousel et nouveaux badges propagés en ES et DE
- **Stabilité** : marquage des notifications au tap dans la popover, confirmation localisée de suppression d'étagère, replay du renommage de bibliothèque si la config n'est pas encore hydratée

## 0.9.0 <small>17 avril 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.8.9-beta.17...v0.9.0-beta.6" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v0.9.0-beta.6" class="changelog-link">release</a>

- **Synchronisation delta des pairs (ADR-028 / ADR-029)** : les rafraîchissements de catalogue pair se font désormais par deltas (ajouts, modifications, suppressions) au lieu d'un pull complet, ce qui réduit drastiquement la bande passante et accélère la découverte des nouveautés chez les pairs
- **Fallback transparent** : repli automatique sur le pull complet legacy si le pair ne supporte pas encore le protocole delta
- **État local préservé** : `firstSeenAt` et l'état "en ligne" sont conservés lors d'un refresh delta (le badge "nouveau" reste cohérent)
- **Sync avatar multi-appareils (ADR-025)** : les avatars de profil se propagent désormais aux appareils liés via `profile_changed`
- **Auto-réparation bibliothèque pair (ADR-030)** : récupération du UUID de bibliothèque via manifeste E2EE, curseur delta préservé après une reset-recovery
- **Carrousel d'activité récente** : nouveau carrousel des derniers ajouts dans la bibliothèque perso et pair, variante repliable pilotée par le scroll, masquage automatique sur petites bibliothèques
- **En-tête collant** : header rétractable avec onglets stickés sur Bibliothèque et Prêts
- **Annuaire Discover** : ouverture sans gate avec CTA de publication dans l'onglet, vue grille de couvertures, badge "nouveau" fiabilisé, demandes d'abonnement entrantes remontées sur la carte Discover, snackbars de confirmation, déverrouillage des bascules approbation et emprunt avec valeurs par défaut prudentes
- **Accessibilité** : tooltips sur 13 IconButtons, libellés sémantiques pour lecteurs d'écran, en-têtes `Semantics` sur la fiche livre
- **Réglages** : regroupement visuel des modules en 4 sections, langage neutralisé, confirmations explicites sur les actions destructives réseau
- **Classement** : synchronisation au démarrage et harmonisation visuelle, timeout côté client avec feedback utilisateur
- **Hub de jeux** : ajout du lien vers le pendu depuis le tableau de bord
- **UI bibliothèque pair** : grille de couvertures par défaut avec RAM bornée, variété de couleurs restaurée sur les placeholders de livres, badge "nouveau" piloté par `added_at` fourni par le propriétaire
- **Annuaire hub** : les clients remontent désormais leur version d'app au hub à l'enregistrement
- **Couverture de livre** : évitement du placeholder gris d'OpenLibrary pour les ISBN inconnus
- **i18n** : 24 chaînes manquantes traduites en espagnol et allemand

## 0.8.9 <small>13 avril 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.8.8-beta.6...v0.8.9-beta.17" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v0.8.9-beta.17" class="changelog-link">release</a>

- **Annuaire hub public** : activation de l'annuaire public avec garde-fous UX et demandes d'emprunt directes depuis les bibliothèques suivies
- **Classement en temps réel (ADR-023)** : push live du leaderboard, affichage cache-first, pré-chauffage au démarrage, bouton de réinitialisation des scores, saut du direct en cellulaire
- **Rappels de prêt** : notifications de rappel d'échéance, deep-links corrigés pour les évènements prêt/retour
- **Fiche livre enrichie** : statut de prêt actif (emprunteur, date d'échéance, badge retard), notes de contact, stepper exemplaires, bouton emprunter désactivé si livre déjà prêté
- **Catalogue pair en direct** : abonnement aux changements des pairs pour rafraîchir la bibliothèque sans action manuelle, re-vérification de connectivité avant sync
- **Couvertures maîtrisées** : plafonnement 300&times;450, ré-encodage JPEG à l'upload, cache ETag, éviction sur 404, proxy hub pour les couvertures des pairs, propagation des couvertures personnalisées au hub
- **Nombre de pages** : champ nombre de pages dans les fiches, formulaires d'ajout/modification et recherche
- **Durée de prêt configurable** : personnalisation de la durée de prêt dans les paramètres, sélection du pair emprunteur dans la boîte de dialogue
- **Formulaires livre** : refonte UX des formulaires d'ajout et de modification
- **Pairs réseau** : avatars des pairs (LAN et relais via hub), ouverture directe de la bibliothèque au tap, polish liste pairs (statut, skeleton, QR plein écran), bouton de partage d'invitation dans la feuille "ajouter une connexion"
- **Robustesse relais (5G/4G)** : republication fiable des credentials à la reconnexion, sync non bloquante, fallback hors-ligne, circuit breaker sur 502, refresh nodeId, timeout de sync
- **Profil hub** : code de récupération de profil, récupération automatique sur 401 (retry avec recovery code avant purge), sauvegarde Keychain renforcée, back-off sur 401 d'enregistrement, URL du hub masquée en release, garde-fous contre le verrouillage permanent du profil
- **Sync multi-appareils** : correction de la synchronisation des auteurs, notes, copies et métadonnées entre appareils liés, propagation du renommage de bibliothèque vers le hub
- **Recherche** : fiabilité améliorée des sources externes, scoring de pertinence, protection contre les recherches concurrentes
- **i18n** : traductions ES/DE complétées (couverture, prêts, notes, récupération), renommage "Copies" en "Exemplaires" (fr)
- **Sécurité & stabilité** : logs sensibles gated en mode debug et identifiants redactés, désérialisation Inventaire, nom de bibliothèque par défaut localisé

## 0.8.8 <small>23 mars 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.8.7-beta.3...v0.8.8-beta.6" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v0.8.8-beta.6" class="changelog-link">release</a>

- **Sync multi-appareils (E2EE)** : synchronisation chiffrée de bout en bout entre appareils liés, appairage bidirectionnel, backfill et déduplication
- **Notes de lecture** : ajout de notes sur les livres avec dictée vocale
- **Livres privés** : possibilité de masquer des livres aux pairs du réseau
- **Descriptions de livres** : récupération automatique depuis OpenLibrary et SUDOC
- **Jeu du pendu** : nouveau mini-jeu ajouté au hub de jeux
- **Onboarding** : messages flash séquencés et refonte du design d'accueil
- **Stabilité** : correction de crashs au premier lancement et au premier scan, récupération du Keystore Android

## 0.8.7 <small>17 mars 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.8.6-alpha.6...v0.8.7-beta.3" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v0.8.7-beta.3" class="changelog-link">release</a>

- **macOS DMG** : distribution via DMG avec runtime sécurisé et repli Keychain résilient
- **Empreinte appareil** : enregistrement du modèle et fingerprint de l'appareil sur le hub
- **Stabilité pairs** : rafraîchissement catalogue, cache hors-ligne, persistance du nom des pairs
- **Notifications** : refonte UX complète, filtre emprunts, correction nom des pairs
- **Compatibilité** : correction `ClipRect` pour Flutter 3.38

## 0.8.6 <small>13 mars 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.8.5-beta.6...v0.8.6-alpha.6" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/releases/tag/v0.8.6-alpha.3" class="changelog-link">release</a>

- **Catalogue hub unifié** : rendu uniforme et chargement plus rapide des bibliothèques pair
- **Scan en masse** : fonctionnalité de scan par lot avec redirection vers l'étagère scannée
- **Statistiques** : quantité et qualité enrichies, couleurs harmonisées avec le profil
- **Localisation** : ajout de l'italien, corrections turques, nettoyage i18n
- **UI** : logo, barre de recherche, bordure nav basse, dates du journal d'opérations

## 0.8.5 <small>7 mars 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.8.4-alpha.4...v0.8.5-beta.6" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/tree/v0.8.5-beta.6" class="changelog-link">tag</a>

- **Fil d'activité** : nouveau flux d'activité avec badges "nouveau"
- **Gestion des emprunts** : demandes d'emprunt, UX notifications, badge statut de lecture modifiable au tap
- **Découverte réseau** : cross-référence noms mDNS avec les pairs sauvegardés, repli 5G
- **UI** : option barre de navigation basse, rafraîchissement instantané des couvertures, quick action partage

## 0.8.4 <small>4 mars 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.8.2-alpha.3...v0.8.4-alpha.4" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/tree/v0.8.4-alpha.4" class="changelog-link">tag</a>

- **Annuaire hub** : écran Explore, suivi/désabonnement de bibliothèques, requêtes entrantes
- **Collections** : refactorisation vers FFI direct, regroupement dans la bibliothèque
- **Navigation web** : connexion et navigation des bibliothèques pair via navigateur web
- **Sync appareil** : module de sécurité sync avec écran de revue
- **Couvertures** : prise de photo via caméra de l'appareil

## 0.8.2 <small>26 février 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.8.1-alpha.2...v0.8.2-alpha.3" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/tree/v0.8.2-alpha.3" class="changelog-link">tag</a>

- **Liens d'invitation courts** : partage de profil simplifié avec URL courte via le hub
- **Bouton partage** : nouveau bouton de partage de profil
- **Accessibilité** : prérequis d'accessibilité ajoutés (travail en cours)

## 0.8.1 <small>25 février 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.8.0-alpha.2...v0.8.1-alpha.2" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/tree/v0.8.1-alpha.2" class="changelog-link">tag</a>

- **Jeu de mémoire** : nouveau mini-jeu avec les couvertures de votre bibliothèque, tableau des scores et animations
- **Puzzle glissant** : jeu de puzzle avec les couvertures, écran dédié et hub de jeux
- **Aide** : section d'aide enrichie
- **Traductions** : ajout du portugais et du turc

## 0.8.0 <small>20 février 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.7.2-alpha.2...v0.8.0-alpha.2" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/tree/v0.8.0-alpha.2" class="changelog-link">tag</a>

- **Chiffrement de bout en bout (E2EE)** : échange de clés par QR code v2, indicateur E2EE dans l'interface, chiffrement des requêtes de prêt
- **Hub relais** : interface de configuration du hub relais dans les paramètres
- **Licence AGPL-3.0** : passage du projet sous licence AGPL-3.0
- **Support CJK** : polices de repli pour japonais, chinois et coréen, squelettes .po
- **Langues** : ajout du bulgare, support des variantes régionales (pt-BR, zh-TW...)
- **Prêts** : approbation automatique configurable, compteur de requêtes en attente

## 0.7.2 <small>13 février 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.7.1-alpha.7...v0.7.2-alpha.2" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/tree/v0.7.2-alpha.2" class="changelog-link">tag</a>

- **Internationalisation** : migration des traductions vers des fichiers .po, recherche multilingue
- **Thème** : personnalisation du thème dans les paramètres, optimisation du thème par défaut
- **Audit UX** : corrections basées sur des personas, déduplication de recherche, résolution de 4 frictions majeures
- **Classement** : corrections de l'affichage du leaderboard sur le profil et entre pairs

## 0.7.1 <small>10 février 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.7.0-alpha.1...v0.7.1-alpha.7" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/tree/v0.7.1-alpha.7" class="changelog-link">tag</a>

- **Module Classement** : leaderboard de gamification entre bibliothèques connectées

## 0.7.0 <small>6 février 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.6.6-alpha.4...v0.7.0-alpha.1" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/tree/v0.7.0-alpha.1" class="changelog-link">tag</a>

- **Découverte P2P** : repli mDNS via hostname.local, suppression du fallback 127.0.0.1
- **Architecture propre** : migration des écrans Flutter vers le pattern Repository
- **Chemin base de données** : migration du dossier d'installation
- **Optimisations** : statut de lecture, recherche en ligne, import, cache pair

## 0.6.6 <small>25 janvier 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/compare/v0.6.5-alpha.21...v0.6.6-alpha.4" class="changelog-link">diff</a> · <a href="https://codeberg.org/bibliogenius/bibliogenius-app/tree/v0.6.6-alpha.4" class="changelog-link">tag</a>

- **Emprunts et prêts** : corrections et améliorations de la fonctionnalité d'emprunt
- **UX/UI** : amélioration des états vides, gestion de la visibilité de l'avatar, amélioration de la recherche
- **Statistiques** : page de statistiques et affichage du tableau de bord améliorés
- **Actions rapides** : nouveau bouton d'actions rapides dans la bannière
- **Installation simplifiée** : suppression de l'assistant de configuration, auto-initialisation, support ES/DE

## 0.6.5 <small>12 janvier 2026</small> &nbsp; <a href="https://codeberg.org/bibliogenius/bibliogenius-app/tree/v0.6.5-alpha.21" class="changelog-link">tag</a>

- **Version initiale alpha** : gestion de bibliothèque personnelle, ajout/scan de livres, recherche en ligne
- **Réseau local** : découverte de pairs via mDNS, navigation dans les bibliothèques voisines
- **Interface** : tableau de bord, collections, étagères, profil avec badges de gamification
