---
title: Importer des livres
description: BiblioGenius importe vos livres depuis Gleeph, Goodreads, Babelio ou n'importe quel fichier CSV, pour rassembler votre bibliothèque au même endroit.
order: 13
group: discovery
---

Vous pouvez importer des livres depuis Gleeph, Goodreads, Babelio ou n'importe quel fichier CSV. Cela vous permet de centraliser votre bibliothèque dans BiblioGenius.

## Sources d'import supportées

- **Gleeph** : l'export ne se télécharge pas depuis l'app, il faut en faire la demande à Gleeph ; vous recevez ensuite un fichier à importer ici
- **Goodreads** : utilisez l'export CSV de Goodreads
- **Babelio** : exportez votre bibliothèque Babelio
- **Fichier CSV ou XLSX** : tout fichier avec des colonnes titre/auteur/ISBN

## Comment importer

![Paramètres de l'application](images/settings-view.png)

1. Allez dans les Paramètres
2. Sélectionnez "Importer & organiser ma bibliothèque"
3. Choisissez "Import fichier (CSV / XLSX)"
4. Suivez les instructions pour importer votre fichier

BiblioGenius enrichit automatiquement les livres importés avec les métadonnées des catalogues externes (couverture, description, etc.).

## Si aucune colonne ISBN n'est reconnue

L'ISBN est ce qui permet ensuite de retrouver couvertures, résumés et éditions. Quand aucune colonne du fichier ne porte un nom reconnu, BiblioGenius s'arrête et vous montre les en-têtes qu'il a lus. Vous pouvez alors **désigner vous-même la colonne** qui contient l'ISBN, ou choisir d'importer sans, en le sachant.

Si vos livres sont déjà entrés sans ISBN lors d'un import précédent, ils ne sont pas perdus : reprenez le même fichier depuis l'écran « Compléter ma bibliothèque », qui retrouve chaque livre et lui rend son ISBN sans créer de doublon. Voir [Mettre à jour les données de mes livres en masse](complete-library.html).

Pour l'opération inverse, sortir vos livres de BiblioGenius, voir [Exporter et sauvegarder](export-backup.html).
