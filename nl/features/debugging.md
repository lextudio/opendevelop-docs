---
title: 'Gratis open-source C#- en .NET-debugger in een IDE'
description: Debug .NET-programma’s op Windows, macOS en Linux met voorwaardelijke onderbrekingspunten, logboekberichten, koppelen aan een proces, gedecompileerde broncode en meerdere programma’s tegelijk.
---

# .NET-programma’s debuggen

OpenDevelop debugt .NET-programma’s op Windows, macOS en Linux. De debugger is [SharpDbg](https://github.com/MattParkerDev/sharpdbg), een open-sourceproject van Matt Parker, geschreven in C#. OpenDevelop gebruikt [een fork](https://github.com/lextudio/sharpdbg) met eigen wijzigingen.

![Een programma dat op een onderbrekingspunt is gestopt, met de variabelen](../../manual/images/debugging.png)

## Wat u kunt doen {#what-you-can-do}

- Stoppen op een regel, alleen onder een voorwaarde, of na een aantal treffers. Een onderbrekingspunt kan ook een bericht schrijven en niet stoppen.
- Stappen, uitvoeren tot de cursor en instellen welke regel als volgende wordt uitgevoerd.
- Variabelen, controle-expressies, de aanroepstack en threads bekijken en een expressie evalueren.
- Koppelen aan een .NET-programma dat al draait.
- Gedecompileerde broncode openen wanneer een bibliotheek geen symbolen heeft.
- Starten met de profielen van `launchSettings.json`.

## Het juiste hulpmiddel vinden {#jobs}

| U wilt | Gebruik |
|---|---|
| De waarden zien terwijl u de code leest | Het programma is gepauzeerd: ze verschijnen achter de regels die ze gebruiken, en een gewijzigde waarde heeft een andere kleur |
| Alleen stoppen wanneer het ertoe doet | Een onderbrekingspunt met een voorwaarde, een aantal treffers of een onderbrekingspunt dat op een ander onderbrekingspunt wacht |
| In een bibliotheek kijken zonder de broncode | [Gedecompileerde code](decompiler.md), met onderbrekingspunten |
| Een programma volgen dat al draait | **Foutopsporing > Koppelen aan proces** |
| Een client en de bijbehorende server debuggen | [Meerdere startprojecten](../manual/several-projects.md) |
| Uitzoeken waarom een programma is gecrasht | **Foutopsporing > Geheugendump debuggen** |
| Eén bestand debuggen | [C#-bestanden zonder project](csharp-scripts.md) |
| Op een telefoon debuggen | [Android- en iOS-apps](mobile.md) |

Voor de eerste twee, de geheugendump en de gedecompileerde code is 6.0.0 of later nodig.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Nieuw in 6.0.0 {#new-in-6-0-0}

De meeste hiervan heb ik op testversies van 6.0.0 op macOS uitgeprobeerd. [Foutopsporing](../manual/debugging.md#more-debugger-windows) vermeldt wat werkte en wat niet. Op Linux is alleen basisfoutopsporing gecontroleerd.

- Meerdere programma’s tegelijk debuggen, zoals [meerdere startprojecten](../manual/several-projects.md).
- Stoppen in de code van een Blazor WebAssembly-pagina, in een Chromium-browser.
- De services van een [Aspire](../manual/aspire.md)-app debuggen, met de Aspire-invoegtoepassing.

- Meer foutopsporingsvensters: Auto, Taken, Parallelle stacks, Parallelle controle, Geheugen, Registers, Disassembly, Snel controleren en Stacktrace-verkenner.
- De Live visuele structuur van een actief WPF-programma.
- Een waarde wijzigen tijdens het debuggen, in de variabelenvensters en in de knopinfo.
- Functie-, tijdelijke en afhankelijke onderbrekingspunten, groepen onderbrekingspunten, momentopnamepunten, Stap in specifieke aanroep, Uitvoeren tot klik en Uitvoeren tot cursor afdwingen.
- Opnieuw koppelen aan het laatste programma met Opnieuw koppelen aan proces.
- Een uitzonderingskaart onder de regel, PerfTips, vastgemaakte datatips en visualizers voor JSON en afbeeldingen.
- De oorspronkelijke symbolen en broncode van een bibliotheek, vóór de decompiler.
- Een geheugendump openen via **Foutopsporing > Geheugendump debuggen**.
- [Code zonder broncode debuggen](../manual/debugging.md#decompiled-code): onderbrekingspunten instellen en stappen in een gedecompileerde bibliotheek.

[Foutopsporing](../manual/debugging.md) in de handleiding bevat de opdrachten en sneltoetsen.

## Niet ondersteund {#not-supported}

Programma’s voor .NET Framework.
