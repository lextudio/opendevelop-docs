---
title: OpenAvalon showcase
description: Real applications built with OpenAvalon, the open-source distribution of WPF and Windows Forms, such as an IDE and a workflow designer.
---

# OpenAvalon showcase

These applications use OpenAvalon. Both began as WPF programs for Windows, and both are open source, so you can read how they did it.

| Application | What it is | Before | With OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | An IDE for C# and .NET | SharpDevelop, for Windows | Windows, macOS and Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | A designer for workflows | .NET Framework 4.5.2, for Windows | .NET 10, for Linux, macOS and Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/) is the IDE that continues SharpDevelop, developed by LeXtudio. SharpDevelop ran only on Windows. With OpenAvalon, the same kind of WPF interface runs on Windows, macOS and Linux: docking,
code editor, designers, debugger, terminal and many tool windows.

![OpenDevelop with its WPF designer](../manual/images/designer.png)

It is also the largest test of OpenAvalon: [its own tests start the real IDE and drive it](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Features](../features/README.md) · [Source code](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

[Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) by Andrei Oros shows how to put a designer for Windows Workflow Foundation into your own application. The original from 2014 needs the .NET Framework and Windows.
In December 2026, its author moved it to .NET 10 and OpenAvalon, with [CoreWF](https://github.com/UiPath/CoreWF) as the workflow runtime.

![Rehosted Workflow Designer, stopped at a breakpoint in a flowchart](/openavalon/showcase/rehosted-workflow-designer.png)

*Picture: Andrei Oros, from the project's repository, [MIT License](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **More than before:** the new version can debug a workflow, with breakpoints, single steps and a call stack. The original could not.
- **Open source helps:** Microsoft's own workflow designer was never ported. This one is based on the designer in the [OpenDevelop add-ins](https://github.com/lextudio/opendevelop-addins).
- **Where it runs:** Linux, macOS and Windows, as its author says in the project's description.

[Source code](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [What changed from the Windows version](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Show your application {#show-your-application}

Do you use OpenAvalon, or are you moving a program to it? Pull requests that add more applications to this page are welcome, also for work that is not finished yet.

Edit [this page](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) in the [documentation repository](https://github.com/lextudio/opendevelop-docs) and say:

- what the application is, with a link to it
- what it ran on before, and on which systems you have tried it with OpenAvalon
- what does not work yet, if you know of something

You can add a picture that we may show, in `public/openavalon/showcase/`. English is enough; we translate the text into Chinese.

If you prefer not to make a pull request, [open an issue](https://github.com/lextudio/openavalon/issues) with the same information.

To bring over a WPF program of your own, start with [Migrating a WPF or Windows Forms program](../ui-framework/migrating.md).
