---
title: 'SharpDevelop a jelenlegi .NET-hez: mi változott az OpenDevelopban'
description: Az OpenDevelop a jelenlegi .NET-en folytatja a SharpDevelopot, Windowson, macOS-en és Ubuntun. Nézze meg, mi maradt meg, mi cserélődött le, és mit érdemes tudni a váltás előtt.
---

# Áttérés a SharpDevelopról

Az OpenDevelop a SharpDevelop elágazása, amely 2026 júliusában jött létre a kód teljes előzményével. Magát a SharpDevelopot már nem fejlesztik. A verziószámozás folytatódik: az OpenDevelop első kiadása az 5.2-es volt, a SharpDevelop 5.1 után.

## Ami megmaradt {#what-stayed}

A munkaterület a paneljeivel, az AvalonEdit szerkesztő, a WPF- és a Windows Forms-tervező, valamint a kiegészítőkkel bővíthető program. Továbbra is ingyenes és nyílt forráskódú.

## Ami változott {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Rendszerek | Windows | Windows, macOS és Ubuntu; a [többi Linux-disztribúció](../manual/installation.md#supported-systems) támogatása lehetőség szerinti |
| Az Ön projektjei | .NET Framework | SDK-stílusú projektek a jelenlegi .NET-hez |
| C# és Visual Basic | NRefactory | Roslyn |
| Hibakereső | Saját, a .NET Frameworkhöz | SharpDbg, a .NET-hez |
| Tervezők | Az IDE-n belül | Saját folyamatokban, így egy hiba nem állítja le az IDE-t |
| Kiegészítő-API | Az AddIn-fa | [OpenDevelop.Extensibility](../../extensibility/README.md); az AddIn-fa elavult |

## A váltás előtt {#before-you-switch}

- Először alakítsa át a SharpDevelop-projektet SDK-stílusúvá, és állítsa át a jelenlegi .NET-re. Az OpenDevelop csak az [SDK-stílusú projekteket](../manual/projects.md#sdk-style) támogatja, és nem végez hibakeresést .NET Framework-programokban.
- A SharpDevelophoz készült kiegészítőket módosítani kell. Lásd: [Áttérés az AddIn-fa API-járól](../../extensibility/from-addin-tree.md).

A teljes történetet az [előzmények](../../history/README.md) mondják el. Következő lépés: [az OpenDevelop telepítése](../manual/installation.md).
