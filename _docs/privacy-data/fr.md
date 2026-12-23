---
title: Où sont stockées mes données
description: BiblioGenius est local d'abord : votre bibliothèque vit sur votre appareil, et cette page dit exactement ce qui en sort, quand, et vers où.
order: 12
group: data
---

BiblioGenius est local d'abord : votre bibliothèque vit dans une base de données sur votre appareil, et l'application fonctionne sans compte et sans connexion. Cette page dit exactement ce qui sort de l'appareil, quand, vers où, et qui peut le lire.

## Sur votre appareil

Vos livres, étagères, collections, étiquettes, exemplaires, prêts et contacts sont stockés localement. Vous pouvez utiliser l'application entière hors ligne : ajouter des livres à la main, les organiser, suivre vos lectures.

## Ce qui quitte l'appareil, et quand

- **Les recherches dans les catalogues externes.** Quand vous scannez un ISBN ou cherchez un titre, la requête part vers les sources activées (BnF, OpenLibrary, Inventaire et d'autres). Ces sources voient donc ce que vous cherchez. Depuis la version 1.7.1, un ISBN qui commence par 978-3, 978-84 ou 978-91 est aussi envoyé à la bibliothèque nationale correspondante : la Deutsche Nationalbibliothek (DNB), la Biblioteca Nacional de España (BNE) ou LIBRIS en Suède. Elle ne reçoit que cet ISBN. Vous choisissez lesquelles interroger dans Paramètres > Sources de recherche.
- **Les couvertures et métadonnées** sont téléchargées depuis ces mêmes sources, puis conservées sur votre appareil.
- **Les suggestions de lecture.** Au démarrage, si vous avez au moins cinq livres lus, en cours, notés ou favoris, l'application peut envoyer à notre serveur, au plus une fois par jour pour chaque série ou auteur, un à trois ISBN de vos livres (livres privés compris), le nom de la série ou de l'auteur et vos langues, sans identifiant de votre bibliothèque. Elle fait de même quand vous ouvrez la page d'un auteur. Le serveur transmet la recherche à Wikidata et à Inventaire. Les envois du démarrage ne demandent aucune action de votre part.
- **Le réseau Wi-Fi.** Sur le même réseau, les autres appareils voient sans chiffrement, même s'ils ne sont pas connectés à votre bibliothèque, son nom et, si les jeux sont activés, vos meilleurs scores. Depuis la version 1.7.0, ils ne lisent votre catalogue partagé que si vous activez **Paramètres > Partage et réseau > Réseau local > Montrer mon catalogue avant connexion**, coupé par défaut. Il leur est alors servi sans chiffrement, avec ses couvertures et les livres que vous souhaitez, mais sans vos livres privés, ni vos notes, évaluations, prix ou état de lecture. Avec une version plus ancienne de l'application, ce catalogue reste lisible par tout appareil du réseau.
- **Le partage avec vos contacts.** Avec une bibliothèque connectée, l'échange passe d'abord par un canal chiffré de bout en bout. En Wi-Fi local, il se fait directement entre les appareils ; si votre appareil est inscrit sur notre serveur, de courts avis chiffrés signalent aussi vos changements de catalogue par le relais. À distance, l'échange passe par un relais de notre serveur, qui ne peut pas en lire le contenu. Seule la demande de connexion initiale y passe en clair : le nom de votre bibliothèque, ses identifiants et ses clés publiques.
- **L'inscription sur notre serveur.** Les fonctions en ligne (échanger à distance avec vos contacts, suivre une bibliothèque, l'annuaire, le compte chiffré) demandent d'inscrire l'appareil sur notre serveur. L'application vous le demande à la première action qui en a besoin. Si vous utilisiez déjà l'une de ces fonctions avant que l'application pose la question, votre accord est déduit de cet usage. L'inscription envoie le profil de votre bibliothèque, le modèle de l'appareil, la version de l'application, une empreinte de l'appareil (forme hachée d'un identifiant fourni par le système), vos abonnements, la liste de vos livres partagés et leurs photos de couverture. Le tableau ci-dessous dit qui peut les lire ; la page [Suppression des données](../data-deletion.html) explique comment en demander la suppression.
- **L'annuaire en ligne**, si vous l'activez avec « Me rendre visible auprès des autres bibliothèques ». Vous pouvez exiger votre approbation avant qu'un nouvel abonné accède à vos livres partagés. Votre ville reste une préférence locale tant que vous ne choisissez pas de la partager.
- **Les demandes d'emprunt via l'annuaire.** Une demande envoyée à une bibliothèque de l'annuaire passe par notre serveur. Quand les applications des deux bibliothèques le permettent (version 1.6.0 ou suivante), l'ISBN et le titre du livre sont chiffrés pour les deux bibliothèques : notre serveur ne les lit pas, mais il voit toujours les deux bibliothèques, les dates et la réponse. Sinon, la demande passe en clair : les deux bibliothèques, l'ISBN et le titre du livre. Elle expire 30 jours après son envoi, qu'elle ait reçu une réponse ou non, puis elle est supprimée dans les 24 heures. Elle est supprimée plus tôt si l'une des deux bibliothèques retire son inscription.
- **Le compte chiffré**, si vous en créez un. Le serveur stocke votre adresse e-mail, le contenu de votre bibliothèque en blocs chiffrés qu'il ne peut pas lire, et la liste des appareils du compte (le nom de chaque appareil et ses clés publiques), signée mais non chiffrée. Voir [Compte chiffré et plusieurs appareils](account-sync.html).

Les suggestions du démarrage et ce que voient les appareils du même Wi-Fi (nom, scores) ne demandent aucune action de votre part. Le reste ne part qu'après un choix de votre part. Comme tout serveur, le nôtre voit l'adresse IP des appareils qui le contactent.

## Qui voit quoi

| Canal | Ce qui passe | Sous quelle forme | Qui peut le lire | Combien de temps |
|---|---|---|---|---|
| Sources de recherche (BnF, DNB, BNE, LIBRIS, OpenLibrary, Inventaire...) | L'ISBN ou les mots cherchés | En clair | Ces sources | Selon leurs propres règles |
| Suggestions de lecture | Un à trois ISBN par série ou auteur (livres privés compris), son nom, vos langues | En clair, sans identifiant de bibliothèque | Notre serveur, puis Wikidata et Inventaire | ISBN reçus et réponses gardés 30 jours au plus, sans lien avec votre appareil |
| Réseau Wi-Fi, appareil non connecté | Nom de la bibliothèque, meilleurs scores aux jeux ; catalogue partagé et couvertures seulement si « Montrer mon catalogue avant connexion » est activé (coupé par défaut depuis la 1.7.0) | En clair | Tout appareil du même réseau | Ce que cet appareil en garde |
| Contacts connectés (Wi-Fi ou relais) | Catalogue partagé, prêts, messages | Chiffré de bout en bout, sauf la demande de connexion initiale ; sur le Wi-Fi, le catalogue partagé n'est lisible en clair que si vous l'avez choisi (ligne ci-dessus) | Vos contacts. Le relais voit la demande de connexion initiale, et la taille et l'heure des autres messages | 7 jours au plus sur le relais |
| Annuaire : profil et abonnements | Nom, description, avatar, site web, nombre de livres, ville si vous la partagez ; qui suit qui ; modèle, empreinte de l'appareil et version de l'application | En clair | Notre serveur. Le profil est public si la bibliothèque est dans l'annuaire | Tant que l'appareil est inscrit |
| Annuaire : liste des livres partagés | ISBN, titre, auteur | Chiffrée pour vos abonnés ; en clair si la bibliothèque est publiée sans approbation, ou si l'un de vos abonnés ne peut pas la déchiffrer (version trop ancienne de l'application, par exemple) | Chiffrée : vos abonnés. En clair : notre serveur, et tout le monde si la bibliothèque est publiée sans approbation | Tant que l'appareil est inscrit, au plus |
| Annuaire : photos de couverture | Les couvertures de vos livres partagés | Chiffrées pour vos abonnés ; en clair si la bibliothèque est publiée sans approbation, ou si l'un de vos abonnés ou de vos contacts connectés ne peut pas les déchiffrer (version trop ancienne de l'application, ou contact connecté qui n'utilise pas les services en ligne, par exemple) | Chiffrées : vos abonnés ; notre serveur voit seulement quels livres ont une photo, leur poids et la date d'envoi. En clair : notre serveur, et tout le monde, car elles sont servies comme des images publiques | Tant que l'appareil est inscrit, au plus |
| Annuaire : demandes d'emprunt | Les deux bibliothèques, l'ISBN et le titre | ISBN et titre chiffrés pour les deux bibliothèques si leurs deux applications le permettent (1.6.0 ou suivante) ; sinon en clair | Les deux bibliothèques. Notre serveur : les deux bibliothèques, les dates et la réponse, plus l'ISBN et le titre quand la demande passe en clair | Supprimée dans les 24 heures après ses 30 jours |
| Compte chiffré | Adresse e-mail ; contenu de la bibliothèque ; liste des appareils | E-mail en clair ; contenu chiffré de bout en bout ; liste signée, non chiffrée | E-mail, noms et clés publiques des appareils : notre serveur. Contenu : vous seul | Tant que le compte existe |

## Les permissions de l'application

Deux permissions Android sont classées « dangereuses » par le système. Voici ce qu'elles servent à faire.

**Caméra.** Le scan des codes-barres pour ajouter un livre, et la lecture des QR codes d'appairage entre bibliothèques.

**Microphone.** Une seule fonction : dicter une note de lecture ou une citation au lieu de la taper. Le bouton micro apparaît dans les champs de notes. La permission est déclarée dans le manifeste de l'application, mais elle n'est demandée qu'à la première utilisation de ce bouton : si vous ne dictez jamais, l'application ne vous la demande jamais.

L'application n'enregistre ni ne conserve aucun son. Seul le texte reconnu est inséré dans le champ de note. La conversion de la parole en texte, elle, est celle du système d'exploitation : l'application utilise la reconnaissance vocale que l'appareil fournit. Ce traitement dépend donc de votre appareil et de ses réglages, et il échappe à l'application. C'est pour cela que la dictée se désactive : la couper dans les Paramètres retire le bouton micro. Elle est active par défaut, sauf sur le profil libraire.

## Un audit indépendant

Exodus Privacy analyse les pisteurs et les permissions des applications Android. Son rapport sur BiblioGenius est public : [voir le rapport Exodus Privacy](https://reports.exodus-privacy.eu.org/fr/reports/com.bibliogenius.app/latest/).


## Choisir ce que les autres voient

Chaque livre a une option « Livre privé » : un livre privé reste dans votre bibliothèque mais n'apparaît jamais aux autres, ni sur votre profil public, ni dans les recherches du réseau. L'option est proposée par défaut ; si vous ne la voyez pas, activez « Livres privés » dans les Paramètres.

Pour vérifier plutôt que croire, ouvrez **« Ce que voient les autres bibliothèques »** : cette liste est la réponse exacte que votre appareil envoie à une bibliothèque qui consulte votre catalogue, produite par le même code, sans recalcul de façade.

{{video:private-book}}

## Sauvegardes

Vous pouvez sortir vos données à tout moment depuis **Paramètres > Sauvegarde et récupération** : export portable, export CSV lisible dans un tableur, ou archive chiffrée restaurable. Voir [Exporter et sauvegarder](export-backup.html).

## Chiffrement

Les échanges avec une bibliothèque connectée passent d'abord par un canal chiffré de bout en bout, en Wi-Fi comme par le relais. Le contenu du compte chiffré et les sauvegardes complètes sont chiffrés avec une clé dérivée de votre phrase secrète ou de votre code de récupération : nous ne pouvons pas les lire.

Ne sont pas chiffrés de bout en bout : la demande de connexion initiale, le catalogue partagé lu sur le Wi-Fi par un appareil non connecté (quand vous l'autorisez, ou avant la version 1.7.0), et la liste des livres d'une bibliothèque publiée sans approbation. Les photos de couverture envoyées à l'annuaire et les demandes d'emprunt via l'annuaire ne sont chiffrées que dans les cas décrits plus haut. Le tableau « Qui voit quoi » ci-dessus dit qui peut les lire.

## Effacer mes données

Sur l'appareil, les Paramètres permettent d'effacer vos livres ou de repartir de zéro. Pour la suppression d'un compte en ligne, suivez la procédure décrite sur la page [Suppression des données](../data-deletion.html).
