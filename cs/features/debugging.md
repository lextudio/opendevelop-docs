---
title: 'Bezplatný open-source ladicí program pro C# a .NET v IDE'
description: Laďte programy .NET ve Windows, macOS a Linuxu s podmíněnými zarážkami, protokolovanými zprávami, připojením k procesu, dekompilovaným zdrojovým kódem a několika programy najednou.
---

# Ladění programů .NET

OpenDevelop ladí programy .NET ve Windows, macOS a Linuxu. Jeho ladicím programem je [SharpDbg](https://github.com/MattParkerDev/sharpdbg), open-source projekt Matta Parkera napsaný v C#. OpenDevelop používá [fork](https://github.com/lextudio/sharpdbg) s vlastními změnami.

![Program zastavený na zarážce se svými proměnnými](../../manual/images/debugging.png)

## Co můžete dělat {#what-you-can-do}

- Zastavit na řádku, jen za určité podmínky nebo po daném počtu zásahů. Zarážka může také zapsat zprávu a nezastavit.
- Krokovat, spustit po kurzor a nastavit řádek, který se provede jako další.
- Prohlížet proměnné, sledované výrazy, zásobník volání a vlákna a vyhodnotit výraz.
- Připojit se k programu .NET, který už běží.
- Otevřít dekompilovaný zdrojový kód, když knihovna nemá symboly.
- Spouštět s profily ze souboru `launchSettings.json`.

## Nalezení správného nástroje {#jobs}

| Chcete | Použijte |
|---|---|
| Vidět hodnoty během čtení kódu | Program je pozastavený: zobrazují se za řádky, které je používají, a změněná hodnota má jinou barvu |
| Zastavit jen tehdy, kdy na tom záleží | Zarážku s podmínkou, s počtem zásahů nebo zarážku čekající na jinou zarážku |
| Nahlédnout do knihovny bez zdrojového kódu | [Dekompilovaný kód](decompiler.md) se zarážkami |
| Sledovat program, který už běží | **Ladění > Připojit k procesu** |
| Ladit klienta a jeho server | [Několik spouštěných projektů](../manual/several-projects.md) |
| Zjistit, proč program spadl | **Ladění > Ladit výpis paměti** |
| Ladit jeden soubor | [Soubory C# bez projektu](csharp-scripts.md) |
| Ladit na telefonu | [Aplikace pro Android a iOS](mobile.md) |

První dvě položky, výpis paměti a dekompilovaný kód vyžadují verzi 6.0.0 nebo novější.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Novinky ve verzi 6.0.0 {#new-in-6-0-0}

Většinu z nich jsem vyzkoušel na testovacích verzích 6.0.0 v macOS. Co fungovalo a co ne, uvádí stránka [Ladění](../manual/debugging.md#more-debugger-windows). V Linuxu je ověřeno jen základní ladění.

- Laďte několik programů najednou, například [několik spouštěných projektů](../manual/several-projects.md).
- Zastavte se v kódu stránky Blazor WebAssembly v prohlížeči založeném na Chromiu.
- Laďte služby aplikace [Aspire](../manual/aspire.md) pomocí doplňku Aspire.

- Další okna ladicího programu: Automatické, Úlohy, Paralelní zásobníky, Paralelní kukátko, Paměť, Registry, Zpětný překlad, Rychlé kukátko a Průzkumník trasování zásobníku.
- Živý vizuální strom běžícího programu WPF.
- Změňte hodnotu během ladění v oknech proměnných i v popisu tlačítka.
- Zarážky na funkci, dočasné a závislé zarážky, skupiny zarážek, body snímku, Krokovat s vnořením do konkrétní metody, Run to Click a Vynutit spuštění ke kurzoru.
- Znovu se připojte k poslednímu programu pomocí Znovu připojit k procesu.
- Karta výjimky pod řádkem, PerfTips, připnuté datové tipy a vizualizéry pro JSON a obrázky.
- Původní symboly a zdrojový kód knihovny, ještě před dekompilátorem.
- Otevřete výpis paměti pomocí **Ladění > Ladit výpis paměti**.
- [Ladění kódu bez zdrojových souborů](../manual/debugging.md#decompiled-code): nastavujte zarážky a krokujte v dekompilované knihovně.

Příkazy a zkratky popisuje v příručce stránka [Ladění](../manual/debugging.md).

## Nepodporováno {#not-supported}

Programy pro .NET Framework.
