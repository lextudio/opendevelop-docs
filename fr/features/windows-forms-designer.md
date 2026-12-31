---
title: 'Concepteur Windows Forms pour Windows, macOS et Linux'
description: Un concepteur visuel Windows Forms gratuit et open source qui fonctionne aussi sous macOS et Linux. Faites glisser des contrôles sur un formulaire et gardez le code dans le fichier Designer.cs.
---

# Concepteur Windows Forms pour Windows, macOS et Linux

OpenDevelop dispose d'un concepteur visuel pour Windows Forms. Il lit et écrit le fichier `.Designer.cs` du formulaire ; il n'a donc pas de format propre.

![Un formulaire dans le concepteur avec un nouveau bouton sélectionné et ses propriétés](../../manual/images/designer-properties.png)

## Ce que vous pouvez faire {#what-you-can-do}

- Faire glisser des contrôles depuis le volet **Boîte à outils** sur un formulaire.
- Les modifier dans le volet **Propriétés** ; chaque modification devient une ligne de code dans `InitializeComponent`.
- Ajouter des gestionnaires d'événements depuis la liste des événements.
- Définir la police, sa taille et ses styles au même endroit.
- Choisir une image dans les ressources du projet. Le formulaire l'affiche sans génération.
- Déplacer et coller des contrôles entre conteneurs et formulaires.
- Définir le texte qu'un `ToolTip` ou un `ErrorProvider` donne à un contrôle.

[Concepteurs visuels](../manual/designers.md#windows-forms) dans le manuel décrit les étapes et indique ce qui a été essayé sur quel système.

## Sous macOS et Linux {#on-macos-and-linux}

Windows Forms de Microsoft ne fonctionne que sous Windows. Sous macOS et Linux, le concepteur a besoin d'un projet qui utilise OpenAvalon, un framework open source qui y fait fonctionner Windows Forms. Pour beaucoup de programmes, il suffit d'une ligne dans le fichier projet. Voir [Migrer un programme Windows Forms](../ui-framework/migrating.md#windows-forms), qui énumère aussi ce qui demande plus de travail.

![Le formulaire de l'exemple de programme dans la vue de conception sous macOS](../../ui-framework/images/winforms-after.png)

## Bon à savoir {#good-to-know}

Une modification ne touche que ses propres instructions, dans l'ordre qu'écrit Visual Studio. Validez votre travail avant de l'essayer sur un formulaire existant.

Ensuite : [installer OpenDevelop](../manual/installation.md).
