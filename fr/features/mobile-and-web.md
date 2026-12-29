---
title: 'OpenDevelop dans le navigateur, sur tablettes Android et iPad'
description: Essayez l'IDE gratuit OpenDevelop dans Chrome ou Edge, sans rien installer. Des versions pour tablettes Android et iPad arrivent bientôt. Ce que chacune sait faire et ce qui lui manque.
---

# Dans le navigateur, sur tablettes Android et iPad {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop fonctionne aussi **dans une page web** : [ide.opendevelop.net](https://ide.opendevelop.net/) propose une préversion de la prochaine version. Des versions pour **tablettes Android**
et pour l'**iPad** arrivent bientôt. Toutes sont le véritable IDE et non une copie réduite : le même environnement de travail, le même éditeur et le même service C# que sur l'ordinateur, dessinés
par [OpenAvalon](/openavalon/).

::: info Les versions Android et iPad ne sont pas encore disponibles
Elles ne peuvent pas être téléchargées aujourd'hui, et il n'y a pas encore de date. Cette page décrit ce que font des versions de développement. Cela peut changer avant la première
publication.
:::

## En un coup d'œil {#at-a-glance}

| | Ordinateur | Navigateur | Tablette Android | iPad |
|---|---|---|---|---|
| État | Publié : [l'installer](../manual/installation.md) | Préversion : [l'ouvrir](https://ide.opendevelop.net/) | Bientôt disponible | Bientôt disponible |
| Nécessite | Windows, macOS sur puce Apple ou Ubuntu, avec .NET 11 | Chrome ou Edge sur un ordinateur | Une tablette ARM64 avec Android 11 ou version ultérieure | iPadOS 17 ou version ultérieure |
| Modifier du code C# avec complétion et signalement des erreurs | Oui, Visual Basic aussi | Oui, Visual Basic aussi | Oui | Oui |
| Générer et restaurer des packages NuGet | Oui | Oui | Oui | Oui |
| Concepteur WPF | Oui | Oui | Oui | Non |
| Concepteur Windows Forms | Oui | Oui | Non | Non |
| Exécuter et déboguer des programmes console, WPF et Windows Forms | Oui | Oui | Oui | Oui |
| Exécuter et déboguer des programmes ASP.NET Core | [Oui](../../manual/web-projects.md) | Non | Oui | Oui |
| Hot Reload | [Oui](../manual/debugging.md#change-code-while-it-runs) | Non | Non | Non |
| Tests unitaires | [Oui](../../manual/unit-testing.md) | Non | xUnit.net v3 et MSTest | Non |
| Publier un programme | [Oui](../../manual/web-projects.md#publish) | Non | Non essayé | Non essayé |
| Git | Oui, avec le Git de votre ordinateur et n'importe quel serveur | Oui, Git lui-même, avec des dépôts GitHub | Oui, Git lui-même | Oui, un Git qui fait partie de l'application |
| Chat avec des agents de programmation | [Oui](../../manual/chat.md) | Non | Non | Non |
| Terminal | Oui, avec le shell de votre système | Oui, avec un petit ensemble de commandes | Oui, avec le shell d'Android | Oui, avec un petit ensemble de commandes |

## Dans le navigateur {#in-the-browser}

Ouvrez [ide.opendevelop.net](https://ide.opendevelop.net/), et l'IDE est là. Il n'y a rien à installer, pas même .NET : un SDK .NET est fourni avec la page.

- **Essayez une idée à tout moment** dans un nouveau projet : un programme console, une fenêtre WPF, un formulaire Windows Forms ou une bibliothèque, en C#, Visual Basic ou F#. Cela ne demande [ni connexion ni préparation](../../manual/web.md#make-a-project).
- **Apprenez C# sans configurer un ordinateur.** Les débutants peuvent [écrire, exécuter et déboguer un premier programme](../../manual/web.md#learn-csharp) sans Visual Studio, sans Visual Studio Code et sans SDK .NET.
- **Il est open source,** comme tout OpenDevelop, sous licence MIT. Chacun peut obtenir [le code](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), le modifier et
  en exécuter une copie.
- **Il travaille dans la page, pas sur un serveur.** L'IDE, les compilateurs et votre programme sont du WebAssembly dans le bac à sable de Chrome ou Edge. Le serveur envoie des fichiers, et il
  transmet les requêtes de Git à GitHub quand vous utilisez Git. Il [ne stocke rien](../../manual/web.md#open-source). Les packages NuGet viennent directement de nuget.org.
- **Il est fait pour tout le travail sur un programme :** créer, modifier, concevoir, générer, exécuter et déboguer.
- **Ouvrez un dépôt GitHub par son adresse :** `https://ide.opendevelop.net/open/<owner>/<repository>` le clone et ouvre sa solution. Validez et envoyez vos modifications avec Git.
  Git nécessite [une connexion à GitHub](../../manual/web.md#github-sign-in) ; tout le reste fonctionne sans.
- **Générez, exécutez et déboguez des programmes console** en C#, Visual Basic et F#. Les points d'arrêt avec conditions, le pas-à-pas, la pile des appels, les variables et les
  exceptions fonctionnent.
- **Ouvrez un dossier de votre ordinateur.** Les modifications vont dans les deux sens. Les fichiers que vous ne gardez pas dans un tel dossier restent dans le navigateur, même après la
  fermeture de la page, jusqu'à ce que vous effaciez les données du site.
- **Concevez des fenêtres WPF et Windows Forms** pour les projets qui utilisent [OpenAvalon](/openavalon/), et exécutez et déboguez le programme dans un onglet ou une fenêtre à part.

Ce qui manque : Chat, Hot Reload, `dotnet publish` et l'exécution de programmes ASP.NET Core. Les fichiers F# ont des couleurs mais pas de
complétion. Firefox et Safari ne sont pas pris en charge. La première visite est un téléchargement volumineux, et le SDK suit quand vous ouvrez un projet ; le
navigateur garde les deux pour la visite suivante.

[OpenDevelop dans le navigateur](../../manual/web.md), dans le manuel, explique comment commencer, quels projets peuvent être exécutés et où se trouvent vos fichiers. Pour décider
vous-même du moment où il change, [placez la version web sur votre propre serveur](../../manual/web-server.md).

## Sur une tablette Android {#on-an-android-tablet}

- **Modifiez et générez** des projets C# sur la tablette elle-même, avec des packages NuGet. La génération ne nécessite ni ordinateur ni serveur.
- **Concevez des fenêtres WPF** au toucher : faites glisser un contrôle depuis la boîte à outils, déplacez-le et modifiez ses propriétés.
- **Exécutez et déboguez** des programmes console, WPF, Windows Forms et ASP.NET Core, ainsi que des tests unitaires xUnit.net v3 et MSTest. Un programme avec des fenêtres recouvre l'IDE pendant son exécution.
- **Utilisez Git lui-même**, dans l'IDE et dans le terminal.
- **Utilisez le terminal**, avec une rangée de touches telles que Échap, Tab et Ctrl qui manquent au clavier virtuel.

Il lui manque le concepteur Windows Forms, les projets F#, Hot Reload, Chat, ainsi que C# et F# Interactive.

Il s'agit ici de l'IDE sur une tablette. Pour créer des applications **pour** Android avec l'IDE de bureau, consultez [Applications Android et iOS](../../features/mobile.md).

## Sur l'iPad {#on-the-ipad}

- **Modifiez, générez et exécutez** des programmes console, WPF, Windows Forms et ASP.NET Core sur l'iPad lui-même. Les packages NuGet fonctionnent, et la génération ne nécessite ni ordinateur ni serveur.
- **Déboguez-les** avec des points d'arrêt, le pas-à-pas, la pile des appels et les variables. Un programme avec des fenêtres s'ouvre dans une fenêtre à lui à côté de l'IDE.
- **Utilisez Git** dans l'IDE et dans le terminal. Il fait partie de l'application.
- **Ouvrez des dossiers de l'app Fichiers** et modifiez les fichiers qui s'y trouvent.
- **Modifiez du code XAML** avec la complétion.

Sur un iPad, tout doit fonctionner dans une seule application. Il n'y a donc ni concepteurs, ni projets F#, ni tests unitaires, ni Hot Reload, ni Chat, et vous ne pouvez pas installer d'AddIns.

## Ce qui a été essayé {#what-was-tried}

Les versions de développement pour Android ont fonctionné sur un émulateur, pas encore sur une vraie tablette, et celles pour l'iPad sur un seul iPad avec iPadOS 17. Ce sont les résultats des développeurs ; je n'ai
pas utilisé ces deux versions pour cette page. J'ai essayé le site public de la version web sur un Mac à puce Apple, dans un
navigateur basé sur Chromium : j'ai généré, exécuté et débogué des programmes console et WPF en C#, et conçu un formulaire en C# et un en Visual Basic.
