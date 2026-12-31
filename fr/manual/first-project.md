---
description: Créez, générez et exécutez votre première application console C# dans OpenDevelop, et ouvrez un projet que vous avez déjà.
---

# Votre premier projet

Cette page crée une application console, la génère et l'exécute.

Elle concerne la version à installer. La [version web](web.md) exécute moins de types de projets et a [ses propres étapes](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Ouvrir un projet que vous avez déjà](walkthroughs/open-existing-project.md), [Apprendre C#](walkthroughs/learn-csharp.md), [Votre premier programme console](walkthroughs/first-console-program.md), [Apprendre Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Créer le projet {#create-the-project}

1. Choisissez **Fichier > Nouveau > Solution**. La fenêtre Nouveau projet s'ouvre. Il peut s'écouler un moment avant que la liste des modèles soit
   remplie.
2. Tapez `console` dans la zone de recherche, sélectionnez **Application console** (Console App) et choisissez **Suivant**. Les modèles viennent du SDK .NET : ceux
   que vous avez installés avec `dotnet new install` figurent donc aussi dans la liste.
3. Entrez le nom de projet `HelloWorld` et choisissez un emplacement. La solution reçoit le même nom, sauf si vous le modifiez.
4. Laissez **Créer un répertoire pour la solution** coché, et choisissez **Créer**.

OpenDevelop crée un fichier solution, `HelloWorld.slnx`, et un dossier pour le projet, puis ouvre la solution. Le
volet **Projets** en montre le contenu, et `Program.cs` s'ouvre dans l'éditeur. Si ce n'est pas le cas, double-cliquez dessus dans ce volet ; je n'ai pas essayé cette étape dans la version finale.

![La nouvelle solution dans le volet Projets, et Program.cs dans l'éditeur](../../manual/images/first-project.png)

Un modèle peut avoir ses propres options, comme le framework à cibler. Elles se trouvent à la deuxième étape de la
fenêtre, à côté du nom. [Types de projets et langages](templates.md) décrit les deux étapes.

## Générer et exécuter {#build-and-run}

1. Choisissez **Construire > Construire la solution**, ou appuyez sur Ctrl+Maj+B (Cmd+Maj+B sous macOS). Le volet **Sortie** montre ce que fait la génération. Si elle trouve des erreurs dans le code, le volet **Liste d'erreurs** les énumère ; double-cliquez sur l'une d'elles pour y accéder.
2. Choisissez **Déboguer > Exécuter sans débogueur**, ou appuyez sur Ctrl+F5 (Alt+F5 sous macOS). Le programme démarre.
3. Appuyez plutôt sur F5 pour l'exécuter dans le débogueur. [Débogage](debugging.md) montre ce que vous pouvez y faire.

## Ouvrir un projet que vous avez déjà {#open-a-project-you-already-have}

Choisissez **Fichier > Ouvrir > Projet/Solution** et sélectionnez une solution ou un fichier projet.
Les projets doivent être [de type SDK](projects.md#sdk-style) ; convertissez d'abord les plus anciens.

Si OpenDevelop ne connaît pas encore le dossier, il demande d'abord si vous lui faites confiance. Générer un projet, ouvrir un concepteur ou exécuter un
analyseur peut exécuter du code de ce dossier : ne choisissez donc **Approuver le dossier** que si vous savez d'où il vient. Sinon, choisissez
**Mode restreint** : vous pouvez lire et modifier les fichiers, avec une coloration de base, mais pas générer, exécuter, déboguer ni tester.

**Outils > Approbation de l'espace de travail** montre les dossiers auxquels vous faites confiance, et vous permet d'approuver le dossier ouvert ou de retirer votre confiance.

Une solution que vous créez dans OpenDevelop est approuvée : j'ai créé un projet console et je l'ai généré aussitôt.

## Ajouter des éléments à la solution {#add-to-the-solution}

- Un nouveau fichier ou dossier : cliquez avec le bouton droit sur le projet dans le volet **Projets** et utilisez son menu **Ajouter**.
- Un autre projet : cliquez avec le bouton droit sur la solution, et choisissez **Ajouter**.
- Un package NuGet : choisissez **Projet > Gestion des packages**.

Si la solution contient plusieurs projets exécutables, sélectionnez celui à démarrer dans le volet **Projets** et choisissez
**Projet > Définir comme projet de démarrage**.
