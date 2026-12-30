---
title: 'SharpDevelop for dagens .NET: Hva som er endret i OpenDevelop'
description: OpenDevelop fører SharpDevelop videre på dagens .NET, på Windows, macOS og Ubuntu. Se hva som er beholdt, hva som er byttet ut, og hva du bør vite før du bytter.
---

# For deg som kommer fra SharpDevelop

OpenDevelop er en forgrening av SharpDevelop, laget i juli 2026 med hele historikken til koden. Selve SharpDevelop utvikles ikke lenger. Versjonsnumrene fortsetter: Den første utgivelsen av OpenDevelop var 5.2, etter SharpDevelop 5.1.

## Hva som er beholdt {#what-stayed}

Arbeidsbenken med panelene, redigeringsprogrammet AvalonEdit, designerne for WPF og Windows Forms, og et program som vokser med tillegg. Det er fortsatt gratis og har åpen kildekode.

## Hva som er endret {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Systemer | Windows | Windows, macOS og Ubuntu; [andre Linux-distribusjoner](../manual/installation.md#supported-systems) støttes etter beste evne |
| Prosjektene dine | .NET Framework | Prosjekter i SDK-stil for dagens .NET |
| C# og Visual Basic | NRefactory | Roslyn |
| Feilsøker | En egen, for .NET Framework | SharpDbg, for .NET |
| Designere | Inne i utviklingsmiljøet | I egne prosesser, slik at en feil ikke stopper utviklingsmiljøet |
| API for tillegg | AddIn-treet | [OpenDevelop.Extensibility](../../extensibility/README.md); AddIn-treet er foreldet |

## Før du bytter {#before-you-switch}

- Flytt først et SharpDevelop-prosjekt til SDK-stil og til dagens .NET. OpenDevelop støtter bare [prosjekter i SDK-stil](../manual/projects.md#sdk-style), og det feilsøker ikke .NET Framework-programmer.
- Et tillegg for SharpDevelop må endres. Se [Flytte fra AddIn-tre-API-et](../../extensibility/from-addin-tree.md).

[Historien](../../history/README.md) forteller alt som har skjedd. Neste: [installer OpenDevelop](../manual/installation.md).
