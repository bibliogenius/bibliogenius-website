+++
title = "Quitter Babelio sans tout ressaisir"
description = "Vous voulez garder vos livres mais changer d'application ? Babelio permet d'exporter votre bibliothèque, et BiblioGenius l'importe avec vos statuts de lecture et vos notes. Ce qui suit vos livres, ce qui reste derrière, et comment faire."
date = 2026-12-17
updated = 2026-12-17
template = "blog/page.html"

[extra]
tags = ["guide", "import"]
+++

Pour quitter Babelio sans ressaisir vos livres, il suffit d'exporter votre bibliothèque depuis le site de Babelio, puis d'ouvrir ce fichier dans une application qui sait le lire. BiblioGenius, l'application gratuite et libre pour cataloguer, ranger et prêter ses livres, reconnaît l'export de Babelio. Vous n'avez besoin d'aucun compte pour cela, et votre bibliothèque reste sur votre appareil par défaut.

Voici les questions qu'on se pose au moment de déménager sa bibliothèque, avec des réponses précises sur ce qui suit vos livres et ce qui reste derrière.

## Est-ce que je dois tout rescanner ?

Non. L'export de Babelio contient l'ISBN de chaque livre, et c'est à partir de lui que BiblioGenius retrouve la couverture et le résumé dans les catalogues publics (BnF, Inventaire.io, OpenLibrary). Une bibliothèque de plusieurs centaines de livres arrive en une seule opération.

Seuls les livres que Babelio a enregistrés sans ISBN arrivent sans lui : c'est le cas de certains livres anciens ou de livres ajoutés à la main. Vous pourrez l'ajouter ensuite sur la fiche du livre.

## Qu'est-ce qui suit mes livres ?

Pour chaque livre, l'export de Babelio donne :

- le titre, l'auteur, l'ISBN, l'éditeur et la date de publication ;
- **votre statut de lecture**, pour ne pas retrouver toute votre bibliothèque en « à lire » : « Lu », « En cours » et « À lire » gardent leur sens, un livre « Abandonné » le reste, et vos « Pense-bête » rejoignent votre liste d'envies ;
- **votre note**, sur cinq.

Babelio écrit les noms sous la forme « Nom Prénom ». BiblioGenius les remet dans l'ordre habituel, pour qu'un même auteur ne figure pas deux fois dans votre bibliothèque.

## Qu'est-ce qui reste sur Babelio ?

Vos critiques et vos citations ne figurent pas dans l'export de Babelio : elles restent sur votre compte Babelio.

L'export contient aussi une date, mais c'est celle de l'ajout du livre sur Babelio, pas celle de votre lecture. BiblioGenius ne la prend donc pas pour une date de lecture.

## Comment récupérer le fichier ?

Connectez-vous à Babelio, puis ouvrez la [page d'export de votre bibliothèque](https://www.babelio.com/export_bib.php). Vous obtenez un fichier CSV avec tous vos livres.

## Comment l'importer dans BiblioGenius ?

1. Ouvrez les **Paramètres**.
2. Choisissez **« Importer & organiser ma bibliothèque »**.
3. Choisissez **« Import fichier (CSV / XLSX) »** et sélectionnez le fichier de Babelio, tel que vous l'avez reçu.

Si une colonne n'est pas reconnue, par exemple celle de l'ISBN, BiblioGenius vous montre les en-têtes du fichier et vous laisse désigner la bonne, au lieu d'importer à moitié sans rien dire. Le détail est dans le guide [Importer des livres](https://bibliogenius.org/docs/import-books.html).

## Est-ce que je perds quelque chose en partant ?

Ce que vous laissez, c'est la partie sociale : les critiques des autres lecteurs, les recommandations, les échanges. BiblioGenius n'est pas un réseau social de lecteurs. Si c'est ce que vous aimez sur Babelio, rien ne vous empêche de garder votre compte pour cela et d'utiliser BiblioGenius pour votre bibliothèque à vous.

Ce que vous gagnez :

- une bibliothèque qui fonctionne sans compte et sans connexion ;
- le prêt entre proches : vous vous connectez à des amis par QR code ou lien d'invitation, vous voyez leurs étagères, vous leur demandez un livre, et chacun sait qui a quoi ;
- une application gratuite, sans publicité, sans abonnement et libre (licence AGPL).

## Et si je veux repartir un jour ?

Vous pouvez exporter toute votre bibliothèque depuis BiblioGenius, en CSV ou en JSON, à tout moment. Une bibliothèque ne devrait jamais être prisonnière d'une application, la nôtre comprise. Voir [Exporter et sauvegarder](https://bibliogenius.org/docs/export-backup.html).

Vous venez de Gleeph ou de Goodreads ? Les étapes pour récupérer votre export sont sur la page [Libérez votre bibliothèque](https://bibliogenius.org/free-your-library.html).
