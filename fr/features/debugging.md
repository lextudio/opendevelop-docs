---
title: 'Débogueur C# et .NET gratuit et open source dans un IDE'
description: Déboguez des programmes .NET sous Windows, macOS et Linux avec des points d'arrêt conditionnels, des messages de journal, l'attachement à un processus, le code source décompilé et plusieurs programmes à la fois.
---

# Déboguer des programmes .NET

OpenDevelop débogue les programmes .NET sous Windows, macOS et Linux. Son débogueur est [SharpDbg](https://github.com/MattParkerDev/sharpdbg), un projet open source de Matt Parker écrit en C#. OpenDevelop utilise [un fork](https://github.com/lextudio/sharpdbg) avec ses propres modifications.

![Un programme arrêté à un point d'arrêt, avec ses variables](../../manual/images/debugging.png)

## Ce que vous pouvez faire {#what-you-can-do}

- Vous arrêter sur une ligne, uniquement sous condition, ou après un nombre de passages. Un point d'arrêt peut aussi écrire un message sans s'arrêter.
- Avancer pas à pas, exécuter jusqu'au point d'insertion et définir la prochaine ligne à exécuter.
- Consulter les variables, les espions, la pile des appels et les threads, et évaluer une expression.
- Vous attacher à un programme .NET déjà en cours d'exécution.
- Ouvrir le code source décompilé quand une bibliothèque n'a pas de symboles.
- Démarrer avec les profils de `launchSettings.json`.

## Trouver le bon outil {#jobs}

| Vous voulez | Utilisez |
|---|---|
| Voir les valeurs pendant que vous lisez le code | Le programme est en pause : elles apparaissent après les lignes qui les utilisent, et une valeur modifiée a une autre couleur |
| Vous arrêter uniquement quand cela compte | Un point d'arrêt avec une condition, un nombre de passages, ou qui attend un autre point d'arrêt |
| Examiner une bibliothèque sans son code source | [Code décompilé](decompiler.md), avec points d'arrêt |
| Suivre un programme déjà en cours d'exécution | **Déboguer > Attacher au processus** |
| Déboguer un client et son serveur | [Plusieurs projets de démarrage](../manual/several-projects.md) |
| Découvrir pourquoi un programme a planté | **Déboguer > Déboguer une image mémoire** |
| Déboguer un seul fichier | [Fichiers C# sans projet](csharp-scripts.md) |
| Déboguer sur un téléphone | [Applications Android et iOS](mobile.md) |

Les deux premiers, l'image mémoire et le code décompilé nécessitent la version 6.0.0 ou ultérieure.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Nouveautés de la version 6.0.0 {#new-in-6-0-0}

J'ai essayé la plupart de ces fonctions sur des versions de test de 6.0.0 sous macOS. [Débogage](../manual/debugging.md#more-debugger-windows) indique ce qui a fonctionné et ce qui n'a pas fonctionné. Sous Linux, seul le débogage de base a été vérifié.

- Déboguer plusieurs programmes à la fois, comme [plusieurs projets de démarrage](../manual/several-projects.md).
- Vous arrêter dans le code d'une page Blazor WebAssembly, dans un navigateur Chromium.
- Déboguer les services d'une application [Aspire](../manual/aspire.md), avec l'AddIn Aspire.

- Davantage de fenêtres de débogage : Automatique, Tâches, Piles parallèles, Espion parallèle, Mémoire, Registres, Code Machine, Espion express et Explorateur de trace de pile.
- L'Arborescence d'éléments visuels en direct d'un programme WPF en cours d'exécution.
- Modifier une valeur pendant le débogage, dans les fenêtres de variables et dans l'info-bulle.
- Points d'arrêt sur fonction, temporaires et dépendants, groupes de points d'arrêt, points d'instantané, Pas à pas détaillé spécifique, Run to Click et Forcer l'exécution jusqu'au curseur.
- Vous rattacher au dernier programme avec Rattacher au processus.
- Une carte d'exception sous la ligne, les PerfTips, les info-bulles de données épinglées et les visualiseurs pour JSON et les images.
- Les symboles et le code source d'origine d'une bibliothèque, avant le décompilateur.
- Ouvrir une image mémoire depuis **Déboguer > Déboguer une image mémoire**.
- [Déboguer du code sans source](../manual/debugging.md#decompiled-code) : définir des points d'arrêt et avancer pas à pas dans une bibliothèque décompilée.

[Débogage](../manual/debugging.md) dans le manuel donne les commandes et les raccourcis.

## Non pris en charge {#not-supported}

Les programmes pour .NET Framework.
