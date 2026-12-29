<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Écrire un complément simple

Ajoutez votre propre commande au menu Outils d'OpenDevelop.

Ceci est la visite guidée **Écrire un complément simple** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Créer le projet de complément {#create}

Choisissez « OpenDevelop Extension », entrez un nom et créez la solution.

Bouton dans l'IDE : **Nouvelle solution**

## 2. Examiner la commande {#look}

Ouvrez HelloCommand.cs depuis le volet « Projets ». \[Contribution\] indique à la génération que la classe ajoute quelque chose à l'IDE. CommandConfiguration contient le nom de la commande et son menu. ExecuteCommandAsync s'exécute quand l'utilisateur la choisit.

## 3. Modifier le message {#change}

Dans ExecuteCommandAsync, remplacez "Hello from" par un texte à vous.

## 4. Essayer le complément {#run}

Appuyez sur F5. Un second OpenDevelop démarre avec votre complément et ses propres réglages. Choisissez votre commande dans son menu Outils.

Bouton dans l'IDE : **Démarrer le débogage**

## 5. Déboguer le complément {#breakpoint}

Cliquez dans la marge à gauche de la ligne qui commence par "string document" pour placer un point d'arrêt, puis choisissez à nouveau votre commande dans le second OpenDevelop. Le premier montre où il s'est arrêté.

## 6. Aller plus loin {#more}

Le guide montre comment ajouter des fenêtres d'outils, des options, des fonctions de l'éditeur et des textes en plusieurs langues, et comment publier votre complément.

[Ouvrir le guide](../../../extensibility/getting-started.md)
