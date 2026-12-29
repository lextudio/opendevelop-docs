<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Apprendre C#

Écrivez un petit programme, exécutez-le et observez-le pas à pas.

Ceci est la visite guidée **Apprendre C#** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait.

## 1. Créer un programme console {#create}

Choisissez « Application console » (Console App), entrez un nom et créez la solution.

Bouton dans l'IDE : **Nouvelle solution**

## 2. Écrire vos premières lignes {#write}

Ouvrez Program.cs depuis le volet « Projets » et remplacez son texte par ces lignes :

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Exécuter le programme {#run}

Appuyez sur F5. Le programme demande votre nom dans le volet « Terminal ». Cliquez-y, tapez votre nom et appuyez sur Entrée.

Bouton dans l'IDE : **Démarrer le débogage**

## 4. Répéter une action {#loop}

Ajoutez une boucle à la fin et appuyez de nouveau sur F5 :

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Remplacez le 3 par un autre nombre et voyez ce qui se passe. Marquez ensuite cette étape comme terminée.

## 5. Observer le programme au travail {#breakpoint}

Cliquez dans la marge à gauche de la ligne de la boucle pour placer un point d'arrêt, puis appuyez sur F5. Le programme s'arrête à cet endroit. Pointez sur i ou name pour voir sa valeur, et appuyez sur F5 pour continuer.

## 6. Continuer à apprendre {#more}

La visite guidée de C# par Microsoft explique le langage pas à pas. Vous pouvez essayer ses exemples dans ce projet.

[Ouvrir la visite guidée de C#](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## En savoir plus {#read-more}

- [Votre premier projet](../first-project.md)
- [Débogage](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
