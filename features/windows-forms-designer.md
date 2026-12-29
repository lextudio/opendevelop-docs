---
title: 'Windows Forms designer for Windows, macOS and Linux'
description: A free, open-source visual Windows Forms designer that also runs on macOS and Linux. Drag controls onto a form and keep the code in the Designer.cs file.
---

# Windows Forms designer for Windows, macOS and Linux

OpenDevelop has a visual designer for Windows Forms. It reads and writes the `.Designer.cs` file of the form, so there is no
format of its own.

![A form in the designer with a new button selected and its properties](../manual/images/designer-properties.png)

## What you can do {#what-you-can-do}

- Drag controls from the **Toolbox** pad onto a form.
- Change them in the **Properties** pad; each change becomes a line of code in `InitializeComponent`.
- Add event handlers from the list of events.
- Set the font, its size and its styles in one place.
- Choose an image from the resources of the project. The form shows it without a build.
- Move and paste controls between containers and forms.
- Set the text that a `ToolTip` or an `ErrorProvider` gives to a control.

[Visual designers](../manual/designers.md#windows-forms) in the manual has the steps, and says what was tried on which system.

## On macOS and Linux {#on-macos-and-linux}

Microsoft's Windows Forms runs only on Windows. On macOS and Linux the designer needs a project that uses OpenAvalon, an
open-source framework that runs Windows Forms there. For many programs that is one line in the project file. See
[Migrating a Windows Forms program](../ui-framework/migrating.md#windows-forms), which also lists what needs more work.

![The form of the sample program in the design view on macOS](../ui-framework/images/winforms-after.png)

## Good to know {#good-to-know}

A change touches only its own statements, in the order that Visual Studio writes.
Commit your work before you try it on an existing form.

Next: [install OpenDevelop](../manual/installation.md).
