---
description: F# dans OpenDevelop. La complétion, l'ordre des fichiers, les références C#, F# Interactive, les scripts, les tests et le débogage, et ce qui ne fonctionne pas.
---

# Projets F#

OpenDevelop ouvre, modifie, génère, exécute et débogue des projets F#. La prise en charge de F# est livrée avec lui et ne nécessite que le SDK .NET. Cette page indique ce qui fonctionne et ce qui ne fonctionne pas.

| Élément | Prise en charge |
|---|---|
| Projets et [modèles](#create-a-project) | Oui |
| [Ordre des fichiers](#file-order) | Oui, affiché et modifiable dans le volet **Projets** |
| [Complétion, erreurs, navigation, renommage](#edit-code) | Oui |
| [Références à des projets C#](#use-a-csharp-project) | Oui. L'éditeur voit les modifications du code C# après une génération |
| [Mise en forme](#format-code) | Avec Fantomas, que vous installez |
| [F# Interactive](#interactive) | Oui |
| [Scripts (`.fsx`)](#scripts) | Partiellement : ils se modifient comme les autres fichiers F# et s'envoient à F# Interactive. F5 ne les exécute pas |
| [Tests unitaires](#test) | Oui, avec Microsoft.Testing.Platform |
| [Débogage](#debug) | Oui. Les expressions s'écrivent en C#, avec [trois opérateurs de F#](#expressions) |
| [Fenêtres WPF](vb-fsharp-desktop.md#events-in-an-f-window) | Oui, avec le concepteur |
| Concepteur Windows Forms | Non. Écrivez le formulaire en code |
| [Analyseurs](#analyzers) d'autres packages | Pas dans l'éditeur |
| [Fournisseurs de types](#type-providers) | Non essayés avec un vrai |
| Rechargement à chaud du code F# | Non |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Apprendre F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Créer un projet {#create-a-project}

Choisissez **Fichier > Nouveau > Solution** et réglez la zone de langage sur F#. La liste vient du SDK .NET. Le SDK 11 propose ces modèles pour F# : **Console App**, **Bibliothèque de classes**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** et les projets de test de xUnit, NUnit et MSTest. OpenAvalon ajoute une [application WPF et une application Windows Forms](vb-fsharp-desktop.md#templates).

La page **Compiler** des options du projet contient les paramètres du compilateur F#, voir [Génération](building.md#project-options).

## L'ordre des fichiers {#file-order}

F# compile les fichiers d'un projet dans l'ordre du fichier projet. Un fichier ne peut utiliser que ce qui se trouve dans les fichiers au-dessus de lui.

- Le volet **Projets** répertorie les fichiers dans cet ordre.
- Pour le changer, faites un clic droit sur un fichier et choisissez **Monter** ou **Descendre**. Un fichier passe devant son voisin, et devant un dossier entier si le voisin en est un. Un fichier situé dans un dossier y reste.
- Pour créer un fichier, faites un clic droit sur le projet et choisissez **Ajouter > Nouvel élément**, puis **F# Source File (.fs)** ou **F# Script (.fsx)**.
- Un nouveau fichier se place au-dessus des autres fichiers de son dossier. Descendez-le s'il a besoin de l'un d'eux.

Si un nom provenant d'un autre fichier n'est « pas défini », regardez d'abord l'ordre. L'éditeur suit le nouvel ordre sans redémarrage.

## Modifier du code {#edit-code}

| Fonctionne | Remarques |
|---|---|
| Complétion et aide sur les paramètres | Aussi pour les types des projets et packages C#. Dans une liste ouverte d'elle-même, Espace et Entrée ne prennent rien tant que vous n'avez pas saisi de lettre ; Tab, si |
| Erreurs et avertissements pendant la saisie | |
| Survol | Type, documentation et assembly d'un nom |
| Accéder à la définition, au type ou à l'implémentation | Y compris dans FSharp.Core |
| Trouver les références, surligner, renommer | Dans tous les fichiers du projet F# |
| Appelants d'une fonction | |
| Types dans la ligne, comme `: float` après un nom | [Indications en ligne](editor.md#hints-while-you-read) |
| Repli, et code grisé exclu par `#if` | |
| Lignes `open` inutilisées et noms inutilisés en gris | |
| Ampoule | Ajoute la ligne `open` pour un nom inconnu, comme `open System.Text` pour `StringBuilder`, ou remplace le nom par un nom similaire. Ajoute les cas manquants d'un `match`, les champs manquants d'un enregistrement et les membres d'une interface. Supprime les parenthèses inutiles |
| Entrée | Après une ligne qui se termine par `=`, `->`, `then`, `do` ou un crochet ouvrant, la ligne suivante commence un cran plus à droite |

**Trouver les symboles de base** et **Trouver les symboles dérivés** ne fonctionnent pas.

La connaissance de F# par l'éditeur vient d'un serveur de langage, FsAutoComplete, qu'OpenDevelop inclut. Il ne démarre pas tant que le dossier est en [Mode restreint](workspace-trust.md).

## Utiliser un projet C# {#use-a-csharp-project}

Un projet F# peut référencer un projet C#. Dans un fichier F#, la complétion, le survol, l'aide sur les paramètres et les erreurs connaissent les types C#. **Aller à la définition** sur un tel type ou membre ouvre le fichier C# de votre solution, et il en va de même pour un projet Visual Basic. **Pas-à-pas détaillé** passe aussi de F# dans le fichier C#.

**Générez après avoir modifié le code C#.** L'éditeur lit la bibliothèque générée du projet C#. Une nouvelle méthode C# n'est « pas définie » dans le fichier F# tant que vous n'avez pas généré.

## Mettre en forme le code {#format-code}

**Editer > Format > Reformater** (Ctrl+K, Ctrl+D) a besoin de [Fantomas](https://fsprojects.github.io/fantomas/), l'outil de mise en forme de F#. Sans lui, rien ne change, et un message propose de l'installer. Vous pouvez aussi l'installer vous-même pour une solution, dans le dossier de la solution :

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Pour l'avoir dans toutes les solutions, utilisez plutôt `dotnet tool install --global fantomas`. J'ai essayé la première façon, mais pas la seconde, ni les boutons du message.

## F# Interactive {#interactive}

**Affichage > F# Interactive** ouvre `dotnet fsi` dans le volet **Terminal**. Sélectionnez du code dans un fichier F# et appuyez sur Alt+Entrée pour l'y exécuter. [C# et F# Interactive](interactive.md) donne les détails.

F# Interactive ne connaît pas votre projet. Chargez d'abord ce dont vous avez besoin :

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Scripts {#scripts}

Un fichier `.fsx` a la complétion, le survol et les marques d'erreur, même hors d'un projet, et Alt+Entrée envoie ses lignes à F# Interactive. F5 ne le démarre pas : le volet **Liste d'erreurs** indique que les fichiers seuls ne sont pas pris en charge. Pour exécuter le script entier, utilisez le volet **Terminal** :

```bash
dotnet fsi script.fsx
```

Vous ne pouvez pas vous arrêter à un point d'arrêt dans un script. Pour cela, placez le code dans un projet console. C# offre davantage ici : voir [Applications basées sur un fichier C#](projects.md#file-based-apps).

## Tester {#test}

Le volet **Tests unitaires** fonctionne avec F# comme avec C#, si le projet de test utilise [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform). Pour un nouveau projet, choisissez **xUnit Test Project**, et dans ses options xUnit **v3**. Les tests sont des fonctions d'un module ou des membres d'une classe, et le volet montre les noms tels que vous les avez écrits, comme celui-ci :

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Donnez au module un autre nom que celui du projet. Avec xUnit v3, un module `Tests` dans un projet `Tests` arrête la génération avec l'erreur FS0247.

## Déboguer {#debug}

Le [débogage](debugging.md) fonctionne comme en C# : points d'arrêt, points d'arrêt sur fonction, messages de journal, pas-à-pas, pile des appels, modification d'une variable et exceptions. Les variables locales montrent les valeurs F# comme F# les écrit, par exemple :

| Valeur | Affichée comme |
|---|---|
| Un enregistrement | `{ Name = "Ada" Age = 36 }`, avec ses champs en dessous |
| Un cas d'une union | `Circle 1.0` |
| Une option | `Some(Circle 1.0)` |
| Une liste | `Length = 2` |

Après la sortie d'une fonction, vous voyez aussi la valeur qu'elle a renvoyée.

### Écrire les expressions en C# {#expressions}

**Espions**, **Espion express**, **Console** et les conditions des points d'arrêt lisent le C#, pas le F#. Trois opérateurs sont ceux de F# tant que le programme est en pause dans du code F# :

| Opérateur | Signification |
|---|---|
| `n = 2` | Compare, comme en F#. `n == 2` fonctionne aussi |
| `n <> 2` | Différent. `n != 2` fonctionne aussi |
| `n <- 2` | Donne à `n` la valeur 2 |

Écrivez tout le reste en C# :

| Au lieu du F# | Écrivez |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` ou <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Autres limites {#debug-limits}

- Dans un bloc `async`, vous ne voyez que les valeurs que le reste du bloc utilise encore. Dans un bloc `task`, regardez sous `this` dans **Variables locales**, ou saisissez le nom dans **Espions**.
- Les valeurs en fin de ligne, que C# affiche pendant que le programme est en pause, sont absentes en F#.

## Analyseurs {#analyzers}

L'éditeur marque les parenthèses inutiles et le code exclu par `#if`. Il ne charge pas les analyseurs F# de packages, comme ceux créés avec le SDK FSharp.Analyzers, et n'a pas d'option pour activer davantage de ses propres vérifications. Vous pouvez toujours exécuter l'outil `fsharp-analyzers` dans le volet **Terminal** ou dans votre génération ; je ne l'ai pas essayé.

## Fournisseurs de types {#type-providers}

Le compilateur comme le serveur de langage chargent un fournisseur de types auquel un projet fait référence. Je n'en ai pas essayé de vrai, comme FSharp.Data ; je ne peux donc pas dire à quel point la complétion fonctionne avec lui. Un fournisseur de types exécute du code du package pendant que vous modifiez. N'ouvrez un tel projet que si vous [lui faites confiance](workspace-trust.md).

## Ce qui a été essayé {#what-was-tried}

Sous macOS avec une puce Apple et le SDK .NET 11, avec le serveur de langage et le débogueur d'une version de test de 6.0.0, mais en dehors de la fenêtre de l'IDE : toutes les parties de cette page sur la modification, le projet C#, la mise en forme, le débogage et les expressions, avec une application console de trois fichiers et une bibliothèque C#, et une exécution d'un projet de test xUnit v3. Les tests propres au projet couvrent l'ordre des fichiers, les noms des tests, le passage de F# vers des fichiers C# et Visual Basic, les touches qui prennent une entrée de la liste de complétion, et l'envoi de code à F# Interactive avec .NET 10 et 11.

Dans la fenêtre de l'IDE sous Ubuntu, avec clavier et souris : la complétion, le survol, les indications et les marques d'erreur dans un projet et dans un script, la ligne `open` de l'ampoule, **Aller à la définition** en F# et vers un fichier C#, la recherche des références, le renommage, le déplacement d'un fichier, le message sur Fantomas, l'envoi d'une ligne à F# Interactive, un point d'arrêt, les variables locales, les comparaisons dans **Espions**, le pas-à-pas dans C#, et une exécution de tests xUnit v3, y compris avec le débogueur. Les autres entrées de l'ampoule, les fichiers créés par **Ajouter > Nouvel élément**, les noms en gris, le cran supplémentaire après Entrée et `<-` sont plus récents que l'essai sous macOS et n'ont pas été essayés dans la fenêtre. Des tests couvrent les deux derniers.
