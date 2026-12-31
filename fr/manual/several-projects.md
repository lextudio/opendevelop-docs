# Plusieurs projets dans une solution

Un vrai programme est souvent plus qu'un projet : une application et une bibliothèque de classes qu'elle utilise. Cette page construit exactement cela et l'exécute. Pour les autres commandes du volet **Projets**, voir [Projets et solutions](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Travailler avec plusieurs projets](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Commencer par l'application {#start-with-the-app}

Créez une **Console App** nommée `App` comme dans [Votre premier projet](first-project.md). Sa solution est `App.slnx`.

## Ajouter une bibliothèque de classes {#add-a-class-library}

Faites un clic droit sur la solution dans le volet **Projets** et choisissez **Ajouter > Nouveau projet...** pour ajouter un deuxième projet, par exemple une **Bibliothèque de classes** nommée `Lib`. **Ajouter > Projet existant...** ajoute un projet déjà présent sur le disque. Pour cette page, la bibliothèque a été créée en dehors de l'IDE et ajoutée à `App.slnx` ; l'étape **Nouveau projet** n'a pas été exécutée.

Donnez une classe à la bibliothèque :

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

La bibliothèque doit cibler la même version de .NET que l'application ou une version antérieure. Si elle en cible une plus récente, la génération s'arrête avec `NU1201: Project Lib is not compatible with net10.0`. Remplacez `TargetFramework` dans le fichier projet de la bibliothèque par la version de l'application. Le modèle d'application console propose .NET 10 si son runtime est installé, et le modèle Bibliothèque de classes peut proposer .NET 11 ; vérifiez donc.

## Ajouter la référence {#add-the-reference}

1. Faites un clic droit sur le projet `App` et choisissez **Ajouter une référence**, ou sélectionnez-le et choisissez **Projet > Ajouter une référence**.
2. Dans la fenêtre **Add Reference - App**, l'onglet **Projets** répertorie les autres projets de la solution. Cochez la case de `Lib`.
3. Choisissez **Ajouter**.

`App.csproj` contient maintenant une ligne `<ProjectReference Include="../Lib/Lib.csproj" />`. L'onglet **Parcourir** ajoute plutôt un assembly depuis le disque. Si la solution n'a aucun autre projet, l'onglet **Projets** le signale.

## L'utiliser et exécuter {#use-it-and-run}

Remplacez le code de `Program.cs` :

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Choisissez **Construire > Construire la solution**. La génération construit d'abord `Lib`, puis `App`, car `App` y fait référence. Exécutez `App` avec **Déboguer > Exécuter sans débogueur**. Le programme affiche `Hello, OpenDevelop!`.

## Quel projet démarre {#which-project-starts}

L'exécution et le débogage démarrent le projet de démarrage, ici `App`. Une bibliothèque ne peut pas démarrer. Pour changer de projet de démarrage, ou pour démarrer plusieurs programmes ensemble, voir [Le projet de démarrage](projects.md#the-startup-project).
