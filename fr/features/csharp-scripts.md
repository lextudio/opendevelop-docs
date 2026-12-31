---
title: 'Exécuter et déboguer un seul fichier C# sans projet'
description: Ouvrez un fichier .cs, appuyez sur F5, et il s'exécute avec des points d'arrêt. Aucun projet nécessaire. Avec les fenêtres C# Interactive et F# Interactive, sous Windows, macOS et Linux.
---

# Fichiers C# sans projet

Pour un petit outil ou un test rapide, vous n'avez besoin ni de solution ni de projet. Ouvrez un fichier `.cs` dans OpenDevelop et appuyez sur F5. Le programme démarre et s'arrête à vos points d'arrêt.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Cette page concerne la version 6.0.0 et les suivantes.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [C# dans un seul fichier](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Exécuter et déboguer un fichier {#run}

Ouvrez le dossier du fichier, puis le fichier.

| Pour | Appuyez sur |
|---|---|
| Déboguer le fichier, avec points d'arrêt et variables | F5 |
| L'exécuter dans le volet **Terminal** | Ctrl+F5 (Alt+F5 sous macOS) |

Le fichier a besoin d'instructions de niveau supérieur ou d'une méthode `Main` statique, et il ne doit y avoir aucun projet C# dans son dossier ni dans un dossier parent. Il s'exécute comme `dotnet run` exécute un fichier ; il vous faut donc le SDK .NET 10 ou ultérieur.

### Lui passer des arguments {#arguments}

Choisissez **Déboguer > Paramètres de lancement de l'application basée sur un fichier**. OpenDevelop écrit un fichier à côté de votre programme, par exemple `hello.run.json` pour `hello.cs`, et l'ouvre. Placez les arguments dans `commandLineArgs`. F5 et Ctrl+F5 les utilisent tous deux, de même que `dotnet run`.

### Sans dossier {#no-folder}

Sans dossier ouvert, ou lorsqu'une solution est ouverte, faites un clic droit dans l'éditeur et choisissez **Déboguer l'application basée sur un fichier** ou **Exécuter l'application basée sur un fichier**.

## Essayer quelques lignes {#interactive}

**Affichage > C# Interactive** et **Affichage > F# Interactive** ouvrent une fenêtre qui exécute le code à mesure que vous le saisissez. Vous pouvez aussi rester dans votre fichier : appuyez sur **Alt+Enter**, et la ligne du point d'insertion s'exécute dans la fenêtre. Appuyez de nouveau pour la ligne suivante.

```text
> var a = 20;
> a + 1
21
```

[C# et F# Interactive](../manual/interactive.md) présente les commandes.

## Lequel utiliser {#choose}

| Vous voulez | Utilisez |
|---|---|
| Essayer une expression ou quelques lignes | C# ou F# Interactive |
| Écrire un petit programme et vous arrêter à des points d'arrêt | Un fichier `.cs` et F5 |
| Travailler avec plusieurs fichiers, des tests ou une interface utilisateur | [Un projet](../manual/first-project.md) |

Quand un fichier devient trop grand, choisissez **Construire > Convertir l'application basée sur un fichier en projet**. OpenDevelop écrit un projet dans un dossier à côté du fichier et conserve le fichier.

## Bon à savoir {#good-to-know}

- C# Interactive ne connaît ni votre projet ni ses packages.
- F# dispose de la fenêtre interactive, mais un fichier F# seul ne démarre pas avec F5.
- J'ai essayé le programme ci-dessus avec un point d'arrêt et un argument, ainsi que les deux fenêtres interactives, sous macOS avec une puce Apple, au moyen de l'automatisation de l'IDE. Je n'ai pas essayé Windows ni Linux.

[Applications basées sur un fichier C#](../manual/projects.md#file-based-apps) dans le manuel donne les détails. Ensuite : [installer OpenDevelop](../manual/installation.md).
