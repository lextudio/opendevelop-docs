# Concepteur .NET MAUI

Le concepteur .NET MAUI affiche une page MAUI sous forme d'une image que vous pouvez modifier, sous macOS, Windows et Linux.

> **Nouveau et en préversion.** L'AddIn fait partie de la release `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) et fonctionne avec OpenDevelop 6.0.0 et version ultérieure. Installez-le depuis le **Gestionnaire d'AddIns**, comme le décrit [AddIns supplémentaires](extra-addins.md). Les programmes qui dessinent les pages sont des programmes distincts sous GPL 3.0 ; le package indique où trouver leur code source.

## Ce dont vous avez besoin {#what-you-need}

- **macOS :** rien de plus.
- **Windows :** le [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux :** GTK 4.12 ou version ultérieure.

Sans le Windows App Runtime ou GTK, vous pouvez modifier le XAML d'une page, mais elle n'est pas dessinée.

## Concevoir une page {#design-a-page}

Ouvrez le fichier `.xaml` d'une page MAUI et choisissez la vue **Design**.

- Cliquez sur un élément pour le sélectionner. Les volets **Propriétés** et **Structure du document** suivent.
- Faites glisser un élément de la **Boîte à outils** dans la page.
- Faites glisser un élément pour le déplacer. Faites glisser une poignée pour modifier sa taille. Dans une disposition en pile, le déplacement change l'ordre.
- Supprimer, couper, copier, coller et annuler fonctionnent avec les touches et le menu contextuel.
- Double-cliquez sur un texte pour le modifier sur place.
- La liste au-dessus de l'image contient les tailles d'un téléphone, d'une tablette et d'un ordinateur de bureau, ainsi que les thèmes clair et sombre.

Chaque modification est écrite dans le XAML de la page.

## Problèmes connus {#known-issues}

- Avec l'image et le XAML côte à côte, le XAML n'affiche une modification qu'après que vous avez cliqué dedans. La modification n'est pas perdue.
- Le XAML MAUI n'a pas de complétion.
- Les aperçus dans l'émulateur Android et le simulateur iOS ne sont pas inclus.
- Sur deux écrans à des échelles différentes, l'image peut paraître floue sur l'un d'eux.

## Ce qui a été essayé {#what-was-tried}

Les développeurs ont installé l'AddIn avec le Gestionnaire d'AddIns dans OpenDevelop 6.0.2 sous Ubuntu (ARM64). La page a été dessinée avec GTK, un bouton a été sélectionné, son texte modifié, et le fichier enregistré. Sous Windows, ils ont utilisé la souris pour sélectionner, déplacer et redimensionner un bouton, et pour annuler, avec une build réalisée juste avant la release. Sous macOS, ils ont essayé une build antérieure dans OpenDevelop 6.0.1. Je n'ai pas essayé cet AddIn.
