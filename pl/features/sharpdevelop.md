---
title: 'SharpDevelop dla aktualnej platformy .NET: co zmieniło się w OpenDevelop'
description: OpenDevelop kontynuuje SharpDevelop na aktualnej platformie .NET, w systemach Windows, macOS i Ubuntu. Zobacz, co pozostało, co zastąpiono i co warto wiedzieć przed przejściem.
---

# Przejście z SharpDevelop

OpenDevelop to rozwidlenie (fork) SharpDevelop, utworzone w lipcu 2026 r. z całą historią kodu. Sam SharpDevelop nie jest już rozwijany. Numery wersji są kontynuowane: pierwszym wydaniem OpenDevelop była wersja 5.2, po SharpDevelop 5.1.

## Co pozostało {#what-stayed}

Środowisko pracy z panelami, edytor AvalonEdit, projektanci WPF i Windows Forms oraz program, który można rozbudowywać dodatkami. Nadal jest bezpłatny i ma otwarty kod źródłowy.

## Co się zmieniło {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Systemy | Windows | Windows, macOS i Ubuntu; [inne dystrybucje systemu Linux](../manual/installation.md#supported-systems) są obsługiwane w miarę możliwości |
| Twoje projekty | .NET Framework | Projekty w stylu SDK dla aktualnej platformy .NET |
| C# i Visual Basic | NRefactory | Roslyn |
| Debuger | Własny, dla .NET Framework | SharpDbg, dla .NET |
| Projektanci | Wewnątrz środowiska IDE | W osobnych procesach, więc awaria nie zatrzymuje środowiska IDE |
| API dodatków | Drzewo AddIn | [OpenDevelop.Extensibility](../../extensibility/README.md); drzewo AddIn jest przestarzałe |

## Przed przejściem {#before-you-switch}

- Najpierw przenieś projekt SharpDevelop do stylu SDK i na aktualną platformę .NET. OpenDevelop obsługuje tylko [projekty w stylu SDK](../manual/projects.md#sdk-style) i nie debuguje programów .NET Framework.
- Dodatek dla SharpDevelop wymaga zmian. Zobacz stronę [Przejście z interfejsu API drzewa AddIn](../../extensibility/from-addin-tree.md).

Całą historię opisuje strona [Historia](../../history/README.md). Dalej: [zainstaluj OpenDevelop](../manual/installation.md).
