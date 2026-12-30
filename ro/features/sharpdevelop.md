---
title: 'SharpDevelop pentru .NET actual: ce s-a schimbat în OpenDevelop'
description: OpenDevelop continuă SharpDevelop pe .NET actual, pe Windows, macOS și Ubuntu. Vedeți ce a rămas, ce a fost înlocuit și ce trebuie să știți înainte de trecere.
---

# Trecerea de la SharpDevelop

OpenDevelop este un fork al SharpDevelop, creat în iulie 2026 cu întregul istoric al codului. SharpDevelop însuși nu mai este dezvoltat. Numerele de versiune continuă: prima versiune OpenDevelop a fost 5.2, după SharpDevelop 5.1.

## Ce a rămas {#what-stayed}

Spațiul de lucru cu panourile lui, editorul AvalonEdit, designerele WPF și Windows Forms și un program care crește prin suplimente. Este în continuare gratuit și open source.

## Ce s-a schimbat {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Sisteme | Windows | Windows, macOS și Ubuntu; pentru [alte distribuții Linux](../manual/installation.md#supported-systems) facem ce putem, fără garanții |
| Proiectele dumneavoastră | .NET Framework | Proiecte în stil SDK pentru .NET actual |
| C# și Visual Basic | NRefactory | Roslyn |
| Depanator | Unul propriu, pentru .NET Framework | SharpDbg, pentru .NET |
| Designere | În interiorul IDE-ului | În procese proprii, astfel încât o defecțiune nu oprește IDE-ul |
| API pentru suplimente | Arborele AddIn | [OpenDevelop.Extensibility](../../extensibility/README.md); arborele AddIn este depreciat |

## Înainte de trecere {#before-you-switch}

- Treceți mai întâi proiectul SharpDevelop la stilul SDK și la .NET actual. OpenDevelop acceptă numai [proiecte în stil SDK](../manual/projects.md#sdk-style) și nu depanează programe .NET Framework.
- Un supliment pentru SharpDevelop trebuie modificat. Consultați [Trecerea de la API-ul arborelui AddIn](../../extensibility/from-addin-tree.md).

[Istoria](../../history/README.md) spune întreaga poveste. Urmează: [instalați OpenDevelop](../manual/installation.md).
