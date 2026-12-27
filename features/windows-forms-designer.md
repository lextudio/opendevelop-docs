---
title: 'Windows Forms designer for Windows, macOS and Linux'
description: A free, open-source visual Windows Forms designer that also runs on macOS and Linux. Drag controls onto a form and keep the code in the Designer.cs file.
---

# Windows Forms designer for Windows, macOS and Linux

OpenDevelop has a visual designer for Windows Forms. It reads and writes the `.Designer.cs` file of the form, so there is no
format of its own.

![A form in the designer with a new button selected and its properties](../manual/images/designer-properties.png)

## What you can do

- Drag controls from the **Toolbox** pad onto a form.
- Change them in the **Properties** pad; each change becomes a line of code in `InitializeComponent`.
- Add event handlers from the list of events.
- Set the font, its size and its styles in one place, from 6.0.0 RC11.
- Choose an image from the resources of the project, from RC11. The form shows it without a build.
- Move and paste controls between containers and forms, from RC11.
- Set the text that a `ToolTip` or an `ErrorProvider` gives to a control, from RC10.

[Visual designers](../manual/designers.md#windows-forms) in the manual has the steps, and says what was tried on which system.

## On macOS and Linux

Microsoft's Windows Forms runs only on Windows. On macOS and Linux the designer needs a project that uses OpenAvalon, an
open-source framework that runs Windows Forms there. For many programs that is one line in the project file. See
[Migrating a Windows Forms program](../ui-framework/migrating.md#windows-forms), which also lists what needs more work.

![The form of the sample program in the design view on macOS](../ui-framework/images/winforms-after.png)

## Good to know

From 6.0.0 RC12, a change touches only its own statements, in the order that Visual Studio writes. In RC11 and older, the order is different, so the first change in a form can touch more lines than you expect.
Commit your work before you try it on an existing form.

Next: [install OpenDevelop](../manual/installation.md).
