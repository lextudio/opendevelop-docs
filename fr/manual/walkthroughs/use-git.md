<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Gérer les versions avec Git

Voyez ce que vous avez modifié, validez-le et retrouvez-le dans l'historique.

Ceci est la visite guidée **Gérer les versions avec Git** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait.

## 1. Ouvrir un dépôt {#open}

Ouvrez une solution dont le dossier est un dépôt Git. Pour une nouvelle solution, exécutez d'abord ces commandes dans le volet « Terminal » :

```bash
git init
dotnet new gitignore
```

## 2. Modifier un fichier {#change}

Modifiez quelques lignes dans l'éditeur et enregistrez le fichier. La marge indique les lignes nouvelles ou modifiées.

## 3. Examiner vos modifications {#changes}

Le volet « Modifications Git » liste les fichiers modifiés. Double-cliquez sur l'un d'eux pour le comparer au dernier commit.

Bouton dans l'IDE : **Afficher les modifications Git**

## 4. Valider {#commit}

Dans le volet « Modifications Git », indexez avec le bouton plus les fichiers qui vont ensemble. Écrivez en quelques mots ce que vous avez fait et choisissez « Commit ». Marquez ensuite cette étape comme terminée.

## 5. Voir l'historique {#history}

Git Workbench affiche tous les commits et toutes les branches. Sélectionnez un commit pour voir ce qu'il a modifié.

Bouton dans l'IDE : **Ouvrir Git Workbench**

## 6. Travailler sur une branche {#branch}

Sur une branche, vous pouvez faire un essai sans toucher à la version principale. Dans Git Workbench, cliquez avec le bouton droit sur le commit le plus récent et créez une branche. Pour revenir à une autre branche, double-cliquez sur son nom. Marquez ensuite cette étape comme terminée.

## En savoir plus {#read-more}

- [Git](../../../manual/git.md)
