---
title: 'Kostnadsfri C#- och .NET-felsökare med öppen källkod i en utvecklingsmiljö'
description: Felsök .NET-program på Windows, macOS och Linux med villkorliga brytpunkter, loggmeddelanden, anslutning till process, dekompilerad källkod och flera program samtidigt.
---

# Felsök .NET-program

OpenDevelop felsöker .NET-program på Windows, macOS och Linux. Dess felsökare är [SharpDbg](https://github.com/MattParkerDev/sharpdbg), ett projekt med öppen källkod av Matt Parker skrivet i C#. OpenDevelop använder [en förgrening](https://github.com/lextudio/sharpdbg) med egna ändringar.

![Ett program stoppat vid en brytpunkt, med dess variabler](../../manual/images/debugging.png)

## Vad du kan göra {#what-you-can-do}

- Stanna på en rad, endast under ett villkor eller efter ett antal träffar. En brytpunkt kan också skriva ett meddelande utan att stanna.
- Stega, kör till markören och ange nästa rad som ska köras.
- Titta på variabler, bevakningar, anropsstacken och trådar, och utvärdera ett uttryck.
- Anslut till ett .NET-program som redan körs.
- Öppna dekompilerad källkod när ett bibliotek saknar symboler.
- Starta med profilerna i `launchSettings.json`.

## Hitta rätt verktyg {#jobs}

| Du vill | Använd |
|---|---|
| Se värdena medan du läser koden | Programmet är pausat: de visas efter raderna som använder dem, och ett ändrat värde har en annan färg |
| Stanna bara när det spelar roll | En brytpunkt med ett villkor, ett träffantal eller en som väntar på en annan brytpunkt |
| Titta in i ett bibliotek utan dess källkod | [Dekompilerad kod](decompiler.md), med brytpunkter |
| Följa ett program som redan körs | **Felsök > Anslut till process** |
| Felsöka en klient och dess server | [Flera uppstartsprojekt](../manual/several-projects.md) |
| Ta reda på varför ett program kraschade | **Felsök > Felsök minnesdump** |
| Felsöka en fil | [C#-filer utan projekt](csharp-scripts.md) |
| Felsöka på en telefon | [Android- och iOS-appar](mobile.md) |

De två första, minnesdumpen och dekompilerad kod kräver 6.0.0 eller senare.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Nytt i 6.0.0 {#new-in-6-0-0}

Jag har provat det mesta av detta på testversioner av 6.0.0 på macOS. [Felsökning](../manual/debugging.md#more-debugger-windows) anger vad som fungerade och vad som inte gjorde det. På Linux är endast grundläggande felsökning kontrollerad.

- Felsök flera program samtidigt, till exempel [flera uppstartsprojekt](../manual/several-projects.md).
- Stanna i koden på en Blazor WebAssembly-sida, i en Chromium-webbläsare.
- Felsök tjänsterna i en [Aspire](../manual/aspire.md)-app, med Aspire-tillägget.

- Fler felsökarfönster: Automatiska, Uppgifter, Parallella stackar, Parallell bevakning, Minne, Register, Disassemblering, Snabbövervakning och Utforskaren för stackspårning.
- Levande visuellt träd för ett WPF-program som körs.
- Ändra ett värde medan du felsöker, i variabelfönstren och i knappbeskrivningen.
- Funktionsbrytpunkter, tillfälliga och beroende brytpunkter, brytpunktsgrupper, ögonblickspunkter, Stega in i ett visst anrop, Run to Click och Framtvinga körning till markören.
- Anslut igen till det senaste programmet med Återanslut till process.
- Ett undantagskort under raden, PerfTips, fästa datatips och visualiserare för JSON och bilder.
- Ett biblioteks ursprungliga symboler och källkod, före dekompilatorn.
- Öppna en minnesdump från **Felsök > Felsök minnesdump**.
- [Felsök kod som saknar källkod](../manual/debugging.md#decompiled-code): ange brytpunkter och stega i ett dekompilerat bibliotek.

[Felsökning](../manual/debugging.md) i handboken beskriver kommandona och kortkommandona.

## Stöds inte {#not-supported}

Program för .NET Framework.
