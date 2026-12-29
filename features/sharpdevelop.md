---
title: 'SharpDevelop for current .NET: what changed in OpenDevelop'
description: OpenDevelop continues SharpDevelop on current .NET, on Windows, macOS and Ubuntu. See what stayed, what was replaced and what to know before you switch.
---

# Coming from SharpDevelop

OpenDevelop is a fork of SharpDevelop, made in July 2026 with the whole history of the code. SharpDevelop itself is no longer
developed. The version numbers continue: the first release of OpenDevelop was 5.2, after SharpDevelop 5.1.

## What stayed {#what-stayed}

The workbench with its pads, the AvalonEdit editor, the WPF and Windows Forms designers, and a program that grows with
add-ins. It is still free and open source.

## What changed {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Systems | Windows | Windows, macOS and Ubuntu; [other Linux distributions](../manual/installation.md#supported-systems) are best effort |
| Your projects | .NET Framework | SDK-style projects for current .NET |
| C# and Visual Basic | NRefactory | Roslyn |
| Debugger | Its own, for .NET Framework | SharpDbg, for .NET |
| Designers | Inside the IDE | In processes of their own, so a fault does not stop the IDE |
| Add-in API | The AddIn tree | [OpenDevelop.Extensibility](../extensibility/README.md); the AddIn tree is deprecated |

## Before you switch {#before-you-switch}

- Move a project of SharpDevelop to SDK style and to current .NET first. OpenDevelop supports only
  [SDK-style projects](../manual/projects.md#sdk-style), and it does not debug .NET Framework programs.
- An add-in for SharpDevelop needs changes. See [Moving from the AddIn-tree API](../extensibility/from-addin-tree.md).

The [history](../history/README.md) tells the whole story. Next: [install OpenDevelop](../manual/installation.md).
