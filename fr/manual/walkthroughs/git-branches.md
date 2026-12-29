<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Fusionner des branches dans Git

Travaillez sur deux branches, fusionnez-les et résolvez un conflit.

Ceci est la visite guidée **Fusionner des branches dans Git** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Ouvrir un dépôt pour s'exercer {#open}

Ouvrez une solution dans un dépôt Git où vous pouvez faire des essais et où tout est validé. La visite guidée « Gérer les versions avec Git » montre comment en créer un.

## 2. Créer une branche {#branch}

Cliquez avec le bouton droit sur le commit le plus récent, choisissez « Créer une branche » et nommez la branche idea. OpenDevelop montre dans le graphe la branche sur laquelle vous êtes.

Bouton dans l'IDE : **Ouvrir Git Workbench**

## 3. Faire un commit sur la branche {#first}

Vérifiez que idea est la branche actuelle : sinon, double-cliquez sur son nom dans le graphe. Modifiez une ligne d'un fichier, enregistrez-le et faites un commit dans le volet « Modifications Git ».

Marquez ensuite cette étape comme terminée.

## 4. Modifier la même ligne sur la branche principale {#second}

Double-cliquez sur le nom de la branche principale dans le graphe. Le fichier retrouve son ancien texte. Modifiez la même ligne d'une autre façon, enregistrez et faites un commit.

Marquez ensuite cette étape comme terminée.

## 5. Fusionner {#merge}

Cliquez avec le bouton droit sur idea dans le graphe et choisissez « Fusionner dans la branche actuelle ». Les deux branches ont modifié la même ligne ; Git ne peut donc pas décider, et le volet « Modifications Git » affiche un conflit. « Interrompre » vous ramènerait à l'état précédent.

Marquez ensuite cette étape comme terminée.

## 6. Résoudre le conflit {#resolve}

Double-cliquez sur le fichier dans le volet « Modifications Git ». Les deux versions sont en haut et le résultat en dessous. Choisissez « Gauche », « Droite » ou « Les deux », ou écrivez la ligne vous-même. Choisissez ensuite « Marquer comme résolu », puis « Continuer » dans le volet « Modifications Git ».

Marquez ensuite cette étape comme terminée.

## 7. Regarder le résultat {#look}

Le graphe montre comment les deux branches se rejoignent. Vous n'avez plus besoin de idea : cliquez avec le bouton droit sur son nom pour la supprimer. Vos commits restent.

Bouton dans l'IDE : **Ouvrir Git Workbench**

## En savoir plus {#read-more}

- [Git](../../../manual/git.md)
