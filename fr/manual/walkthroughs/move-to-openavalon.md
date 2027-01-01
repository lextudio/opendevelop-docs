<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Exécuter un programme WPF ou Windows Forms sur tous les systèmes

Faites passer un programme de WPF ou Windows Forms de Microsoft à OpenAvalon. Pour beaucoup de programmes, une seule ligne suffit.

Ceci est la visite guidée **Exécuter un programme WPF ou Windows Forms sur tous les systèmes** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Préparer le programme {#prepare}

Validez votre travail dans un commit afin de pouvoir revenir en arrière. Le projet doit être de style SDK et cibler .NET 10 ou .NET 11. Mettez d'abord à niveau un programme plus ancien sous Windows et vérifiez qu'il fonctionne encore. Marquez ensuite cette étape comme terminée.

## 2. Modifier une ligne {#line}

Ouvrez la solution. Dans le volet « Projets », cliquez avec le bouton droit sur le projet et choisissez « Modifier le fichier projet ». Remplacez la première ligne par celle-ci, ne modifiez rien d'autre et enregistrez le fichier :

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.244">
```

## 3. Le générer {#build}

Appuyez sur Ctrl+Maj+B. La première génération télécharge OpenAvalon. Votre XAML et votre code restent tels quels. Si la génération signale une erreur, cherchez-la dans le guide de la dernière étape. Marquez ensuite cette étape comme terminée.

## 4. Regarder la conception {#design}

Ouvrez une fenêtre ou un formulaire. La vue de conception l'affiche, y compris sous macOS et Linux. Marquez ensuite cette étape comme terminée.

## 5. Exécuter le programme {#run}

Appuyez sur F5 et essayez chaque fenêtre. Si vous le pouvez, essayez aussi le programme sur un deuxième système.

Bouton dans l'IDE : **Démarrer le débogage**

## 6. Aller plus loin {#more}

Le guide indique ce qui demande plus de travail, comme les appels directs à Windows et les contrôles d'autres éditeurs.

[Ouvrir le guide](../../ui-framework/migrating.md)

## En savoir plus {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
