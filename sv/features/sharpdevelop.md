---
title: 'SharpDevelop för aktuell .NET: vad som har ändrats i OpenDevelop'
description: OpenDevelop för SharpDevelop vidare på aktuell .NET, på Windows, macOS och Ubuntu. Se vad som finns kvar, vad som har ersatts och vad du behöver veta innan du byter.
---

# Om du kommer från SharpDevelop

OpenDevelop är en förgrening av SharpDevelop, gjord i juli 2026 med kodens hela historik. Själva SharpDevelop utvecklas inte längre. Versionsnumren fortsätter: den första utgåvan av OpenDevelop var 5.2, efter SharpDevelop 5.1.

## Vad som finns kvar {#what-stayed}

Arbetsmiljön med sina paneler, redigeraren AvalonEdit, WPF- och Windows Forms-designerna och ett program som växer med tillägg. Det är fortfarande kostnadsfritt och har öppen källkod.

## Vad som har ändrats {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| System | Windows | Windows, macOS och Ubuntu; [andra Linux-distributioner](../manual/installation.md#supported-systems) stöds i mån av möjlighet |
| Dina projekt | .NET Framework | Projekt i SDK-stil för aktuell .NET |
| C# och Visual Basic | NRefactory | Roslyn |
| Felsökare | En egen, för .NET Framework | SharpDbg, för .NET |
| Designers | Inuti utvecklingsmiljön | I egna processer, så att ett fel inte stoppar utvecklingsmiljön |
| API för tillägg | AddIn-trädet | [OpenDevelop.Extensibility](../../extensibility/README.md); AddIn-trädet är inaktuellt |

## Innan du byter {#before-you-switch}

- Flytta först ett SharpDevelop-projekt till SDK-stil och till aktuell .NET. OpenDevelop stöder endast [projekt i SDK-stil](../manual/projects.md#sdk-style), och det felsöker inte .NET Framework-program.
- Ett tillägg för SharpDevelop behöver ändras. Se [Flytta från AddIn-trädets API](../../extensibility/from-addin-tree.md).

[Historiken](../../history/README.md) berättar hela historien. Nästa: [installera OpenDevelop](../manual/installation.md).
