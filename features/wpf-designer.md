---
title: 'WPF designer for Windows, macOS and Linux'
description: A free, open-source visual WPF designer that also runs on macOS and Linux. Drag controls, set properties and events, and keep clean XAML.
---

# WPF designer for Windows, macOS and Linux

OpenDevelop has a visual designer for WPF windows. The picture and the XAML are side by side, and a change in the designer is
a change in the XAML file.

![A WPF window in the designer, with the Toolbox pad next to it](../manual/images/designer-tools.png)

## What you can do {#what-you-can-do}

- Drag controls from the **Toolbox** pad onto the window.
- Type XAML, and see the design [follow while you type](../manual/designers.md#live-design).
- Select an element in the picture or in the **Outline**, and change it in the **Properties** pad.
- Add an event handler: the designer writes the attribute in the XAML and the empty method in the code. This works in C#, Visual Basic and F#.
- See a change in a running program with XAML Hot Reload.

[Visual designers](../manual/designers.md) in the manual has the steps.

## Which projects work where {#which-projects-work-where}

| Your project uses | Windows | macOS and Linux |
|---|---|---|
| Microsoft WPF | Drawn by Microsoft WPF itself | Not drawn: Microsoft WPF runs only on Windows |
| [OpenAvalon](../ui-framework/README.md) | Yes | Yes |

OpenAvalon is an open-source framework that runs WPF programs on all three systems. For many programs the change is the first line of the project file, and the XAML and
C# files stay the same. [Migrating a WPF program](../ui-framework/migrating.md) shows it with a sample, and lists what needs
more work.

![The same window in the design view on macOS after the change](../ui-framework/images/wpf-after.png)

## Questions {#questions}

### Is the designer free? {#is-the-designer-free}

Yes. OpenDevelop has the MIT license, also for commercial work.

### Can I design a WPF window on a Mac? {#can-i-design-a-wpf-window-on-a-mac}

Yes, if the project uses OpenAvalon. [Your first OpenAvalon program](../ui-framework/first-program.md) starts from nothing.

Next: [install OpenDevelop](../manual/installation.md).
