---
title: 'Property editors for WPF and Windows Forms on Windows, macOS and Linux'
description: Set fonts, colors, gradients, sizes and margins in the free OpenDevelop IDE without typing values by hand, for WPF windows and Windows Forms forms.
---

# Property editors for WPF and Windows Forms

The **Properties** pad of OpenDevelop shows what you can change about the element that you selected in a design. From 6.0.0,
fonts, colors and layout have editors of their own there. They look the same for a WPF window and for a Windows Forms form.

## What you can do {#what-you-can-do}

- **Font:** choose the family, the size and the styles [in one place](../manual/designers.md#font-area).
- **Color:** pick a color, or type its numbers, [below the property](../manual/designers.md#brush-area). The design shows it at once.
- **Gradient:** give a WPF element a brush with several colors, and move them in a bar.
- **Size and position:** type both numbers [in one line](../manual/designers.md#layout-area). WPF has buttons for the alignment instead of a position.
- **Margin and padding:** use a box for each side, or type `8,4` in one box to set all four.
- **Events:** type the name of a handler beside an event, and the designer [writes the method](../manual/designers.md#event-names).

One **Undo** takes back one change.

## What becomes of your code {#what-becomes-of-your-code}

The pad has no format of its own. A change in a WPF window is an attribute or an element in the XAML. A change in a form is a line in
`InitializeComponent`, such as this one for a color with a name:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Good to know {#good-to-know}

- Windows Forms has no gradients or images in this editor, because its colors are plain colors.
- For Microsoft's WPF and Windows Forms, the design view works only on Windows. On macOS and Linux, the project needs
  [OpenAvalon](../ui-framework/migrating.md).
- I tried these editors on macOS with Apple silicon, with a test version of 6.0.0. The manual says
  [what was tried and what was not](../manual/designers.md#brush-area).

See also the [WPF designer](wpf-designer.md) and the [Windows Forms designer](windows-forms-designer.md).
Next: [install OpenDevelop](../manual/installation.md).
