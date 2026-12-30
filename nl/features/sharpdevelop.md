---
title: 'SharpDevelop voor het huidige .NET: wat er in OpenDevelop is veranderd'
description: OpenDevelop zet SharpDevelop voort op het huidige .NET, op Windows, macOS en Ubuntu. Lees wat is gebleven, wat is vervangen en wat u moet weten voordat u overstapt.
---

# Overstappen van SharpDevelop

OpenDevelop is een fork van SharpDevelop, gemaakt in juli 2026 met de hele geschiedenis van de code. SharpDevelop zelf wordt niet meer ontwikkeld. De versienummers lopen door: de eerste release van OpenDevelop was 5.2, na SharpDevelop 5.1.

## Wat is gebleven {#what-stayed}

De werkomgeving met haar hulpvensters, de editor AvalonEdit, de designers voor WPF en Windows Forms, en een programma dat met invoegtoepassingen groeit. Het is nog steeds gratis en open source.

## Wat is veranderd {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Systemen | Windows | Windows, macOS en Ubuntu; [andere Linux-distributies](../manual/installation.md#supported-systems) naar beste vermogen |
| Uw projecten | .NET Framework | Projecten in SDK-stijl voor het huidige .NET |
| C# en Visual Basic | NRefactory | Roslyn |
| Debugger | Een eigen debugger, voor .NET Framework | SharpDbg, voor .NET |
| Designers | Binnen de IDE | In eigen processen, zodat een fout de IDE niet stopt |
| API voor invoegtoepassingen | De AddIn-structuur | [OpenDevelop.Extensibility](../../extensibility/README.md); de AddIn-structuur is verouderd |

## Voordat u overstapt {#before-you-switch}

- Zet een SharpDevelop-project eerst over naar SDK-stijl en naar het huidige .NET. OpenDevelop ondersteunt alleen [projecten in SDK-stijl](../manual/projects.md#sdk-style) en kan geen .NET Framework-programma’s debuggen.
- Een invoegtoepassing voor SharpDevelop moet worden aangepast. Zie [Overstappen van de API met de AddIn-structuur](../../extensibility/from-addin-tree.md).

De [geschiedenis](../../history/README.md) vertelt het hele verhaal. Volgende stap: [OpenDevelop installeren](../manual/installation.md).
