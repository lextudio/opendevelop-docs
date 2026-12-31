---
title: 'Décompilateur et débogueur .NET gratuit pour Windows, macOS et Linux'
description: Ouvrez une DLL ou un package NuGet en tant que projet C# en lecture seule, orientez-vous dans ses types et déboguez le code décompilé avec des points d'arrêt. Gratuit et open source.
---

# Décompiler et déboguer une bibliothèque .NET

Ouvrez une bibliothèque compilée dans OpenDevelop : elle devient un projet C# en lecture seule à côté du vôtre. Vous la lisez avec le même éditeur, vous y cherchez avec les mêmes commandes et vous vous y arrêtez avec le même débogueur. Le décompilateur est le moteur d'[ILSpy](https://github.com/icsharpcode/ILSpy).

![Le programme est arrêté à un point d'arrêt dans le code décompilé de Newtonsoft.Json, avec ses types à gauche et les variables en dessous](../../features/images/decompiled-debugging.jpg)

Cette page concerne la version 6.0.0 et les suivantes.

## Ouvrir une DLL en tant que projet {#open}

Choisissez **Fichier > Ouvrir > Assembly...** et sélectionnez un `.dll`, un `.exe` ou un package NuGet. Vous n'avez besoin d'aucune solution, et il n'y a rien à exporter ni à configurer. L'assembly apparaît dans le volet **Projets**.

Vous y voyez ses espaces de noms, ses types et ses membres, avec les types de base et les types dérivés de chaque type. Double-cliquez sur l'un d'eux pour ouvrir son code.

[Lire un assembly sans son code source](../manual/assemblies.md) décrit les étapes.

## Déboguer du code dont vous n'avez pas la source {#debug}

Quand votre programme s'arrête, ouvrez un frame d'une bibliothèque dans la fenêtre **Pile des appels**. OpenDevelop décompile la bibliothèque et montre l'instruction en cours d'exécution. À partir de là, tout fonctionne comme dans votre propre code :

- Définissez des points d'arrêt dans le fichier décompilé. Ils sont de nouveau atteints au prochain démarrage du programme.
- Exécutez les instructions pas à pas.
- Examinez les variables locales.

Si le débogueur trouve les symboles et le code source d'origine de la bibliothèque, il les affiche à la place. [Déboguer du code sans source](../manual/debugging.md#decompiled-code) explique comment, et que faire si aucun code ne s'ouvre.

## Utiliser le reste de l'IDE {#in-the-ide}

- **Aller à la définition** sur un type d'une bibliothèque ouvre son code.
- **Trouver les références** va de votre code vers un assembly ouvert, et inversement.
- **Analyser** montre où un type ou un membre est utilisé.
- **Afficher l’IL** ouvre l'IL, avec éventuellement les instructions C# entre les instructions IL.
- **Enregistrer en tant que projet C#...** écrit le code dans un dossier.

La recherche, les tables de métadonnées, les ressources et la comparaison de deux assemblys du décompilateur sont également présentes. Si vous connaissez ILSpy, voyez [Utiliser OpenDevelop à la place d'ILSpy](../manual/ilspy.md).

## Bon à savoir {#good-to-know}

- Le code est produit à partir du fichier compilé. Il peut différer du code source d'origine, et un projet enregistré peut ne pas se générer sans modifications.
- Une grande bibliothèque prend du temps la première fois que vous la déboguez. La bibliothèque de base de .NET a pris 20 à 25 secondes sur mon ordinateur.
- Les programmes pour .NET Framework peuvent être lus, mais pas débogués.

J'ai essayé cela sous macOS et Linux, surtout au moyen de l'automatisation de l'IDE, et les développeurs ont essayé le débogage sous Windows. Les pages du manuel indiquent ce qui n'a pas été essayé.

Ensuite : [installer OpenDevelop](../manual/installation.md).
