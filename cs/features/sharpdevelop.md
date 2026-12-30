---
title: 'SharpDevelop pro současný .NET: co se v OpenDevelopu změnilo'
description: OpenDevelop je pokračováním SharpDevelopu na současném .NET, ve Windows, macOS a Ubuntu. Přečtěte si, co zůstalo, co bylo nahrazeno a co byste měli vědět před přechodem.
---

# Přechod ze SharpDevelopu

OpenDevelop je fork SharpDevelopu, který vznikl v červenci 2026 s celou historií kódu. Samotný SharpDevelop se už nevyvíjí. Čísla verzí pokračují: první vydání OpenDevelopu mělo číslo 5.2, po SharpDevelopu 5.1.

## Co zůstalo {#what-stayed}

Pracovní prostředí s panely, editor AvalonEdit, návrháři WPF a Windows Forms a program, který se rozšiřuje pomocí doplňků. Stále je bezplatný a open source.

## Co se změnilo {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Systémy | Windows | Windows, macOS a Ubuntu; [ostatní distribuce Linuxu](../manual/installation.md#supported-systems) podle možností |
| Vaše projekty | .NET Framework | Projekty ve stylu SDK pro současný .NET |
| C# a Visual Basic | NRefactory | Roslyn |
| Ladicí program | Vlastní, pro .NET Framework | SharpDbg, pro .NET |
| Návrháři | Uvnitř IDE | Ve vlastních procesech, takže jejich chyba nezastaví IDE |
| Rozhraní API pro doplňky | Strom AddIn | [OpenDevelop.Extensibility](../../extensibility/README.md); strom AddIn je zastaralý |

## Než přejdete {#before-you-switch}

- Projekt ze SharpDevelopu nejdřív převeďte na styl SDK a na současný .NET. OpenDevelop podporuje jen [projekty ve stylu SDK](../manual/projects.md#sdk-style) a programy pro .NET Framework neladí.
- Doplněk pro SharpDevelop vyžaduje změny. Viz [Přechod z rozhraní API stromu AddIn](../../extensibility/from-addin-tree.md).

Celý příběh najdete na stránce [Historie](../../history/README.md). Další krok: [nainstalujte OpenDevelop](../manual/installation.md).
