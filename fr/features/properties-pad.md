---
title: 'Éditeurs de propriétés pour WPF et Windows Forms sous Windows, macOS et Linux'
description: Définissez polices, couleurs, dégradés, tailles et marges dans l'IDE gratuit OpenDevelop sans saisir les valeurs à la main, pour les fenêtres WPF et les formulaires Windows Forms.
---

# Éditeurs de propriétés pour WPF et Windows Forms

Le volet **Propriétés** d'OpenDevelop montre ce que vous pouvez modifier sur l'élément sélectionné dans un design. À partir de 6.0.0, les polices, les couleurs et la disposition y ont leurs propres éditeurs. Ils ont le même aspect pour une fenêtre WPF et pour un formulaire Windows Forms.

## Ce que vous pouvez faire {#what-you-can-do}

- **Police :** choisissez la famille, la taille et les styles [au même endroit](../manual/designers.md#font-area).
- **Couleur :** choisissez une couleur, ou saisissez ses valeurs, [sous la propriété](../manual/designers.md#brush-area). Le design la montre immédiatement.
- **Dégradé :** donnez à un élément WPF un pinceau à plusieurs couleurs et déplacez-les sur une barre.
- **Taille et position :** saisissez les deux nombres [sur une seule ligne](../manual/designers.md#layout-area). WPF a des boutons pour l'alignement à la place d'une position.
- **Marge et marge intérieure :** utilisez une zone pour chaque côté, ou saisissez `8,4` dans une zone pour définir les quatre.
- **Événements :** saisissez le nom d'un gestionnaire à côté d'un événement, et le concepteur [écrit la méthode](../manual/designers.md#event-names).

Un seul **Défaire** reprend une modification.

## Ce que devient votre code {#what-becomes-of-your-code}

Le volet n'a pas de format propre. Une modification dans une fenêtre WPF est un attribut ou un élément du XAML. Une modification dans un formulaire est une ligne dans `InitializeComponent`, comme celle-ci pour une couleur nommée :

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Bon à savoir {#good-to-know}

- Windows Forms n'a pas de dégradés ni d'images dans cet éditeur, car ses couleurs sont des couleurs unies.
- Pour WPF et Windows Forms de Microsoft, la vue de conception ne fonctionne que sous Windows. Sous macOS et Linux, le projet a besoin d'[OpenAvalon](../ui-framework/migrating.md).
- J'ai essayé ces éditeurs sous macOS avec une puce Apple, avec une version de test de 6.0.0. Le manuel indique [ce qui a été essayé et ce qui ne l'a pas été](../manual/designers.md#brush-area).

Voir aussi le [concepteur WPF](wpf-designer.md) et le [concepteur Windows Forms](windows-forms-designer.md). Ensuite : [installer OpenDevelop](../manual/installation.md).
