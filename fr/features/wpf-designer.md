---
title: 'Concepteur WPF pour Windows, macOS et Linux'
description: Un concepteur visuel WPF gratuit et open source qui fonctionne aussi sous macOS et Linux. Faites glisser des contrôles, définissez les propriétés et les événements, et gardez un XAML propre.
---

# Concepteur WPF pour Windows, macOS et Linux

OpenDevelop dispose d'un concepteur visuel pour les fenêtres WPF. L'image et le XAML sont côte à côte, et une modification dans le concepteur est une modification du fichier XAML.

![Une fenêtre WPF dans le concepteur, avec le volet Boîte à outils à côté](../../manual/images/designer-tools.png)

## Ce que vous pouvez faire {#what-you-can-do}

- Faire glisser des contrôles depuis le volet **Boîte à outils** sur la fenêtre.
- Saisir du XAML et voir le design [suivre pendant la saisie](../manual/designers.md#live-design).
- Sélectionner un élément dans l'image ou dans **Structure du document**, et le modifier dans le volet **Propriétés**.
- Ajouter un gestionnaire d'événement : le concepteur écrit l'attribut dans le XAML et la méthode vide dans le code. Cela fonctionne en C#, Visual Basic et F#.
- Voir une modification dans un programme en cours d'exécution avec le Rechargement à chaud XAML.

[Concepteurs visuels](../manual/designers.md) dans le manuel décrit les étapes.

## Quels projets fonctionnent où {#which-projects-work-where}

| Votre projet utilise | Windows | macOS et Linux |
|---|---|---|
| Microsoft WPF | Dessiné par Microsoft WPF lui-même | Non dessiné : Microsoft WPF ne fonctionne que sous Windows |
| [OpenAvalon](../ui-framework/README.md) | Oui | Oui |

OpenAvalon est un framework open source qui exécute des programmes WPF sur les trois systèmes. Pour beaucoup de programmes, le changement porte sur la première ligne du fichier projet, et les fichiers XAML et C# restent les mêmes. [Migrer un programme WPF](../ui-framework/migrating.md) le montre avec un exemple et énumère ce qui demande plus de travail.

![La même fenêtre dans la vue de conception sous macOS après la modification](../../ui-framework/images/wpf-after.png)

## Questions {#questions}

### Le concepteur est-il gratuit ? {#is-the-designer-free}

Oui. OpenDevelop est sous licence MIT, y compris pour un usage commercial.

### Puis-je concevoir une fenêtre WPF sur un Mac ? {#can-i-design-a-wpf-window-on-a-mac}

Oui, si le projet utilise OpenAvalon. [Votre premier programme OpenAvalon](../ui-framework/first-program.md) part de zéro.

Ensuite : [installer OpenDevelop](../manual/installation.md).
