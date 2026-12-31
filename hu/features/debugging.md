---
title: 'Ingyenes, nyílt forráskódú C#- és .NET-hibakereső egy IDE-ben'
description: .NET-programok hibakeresése Windowson, macOS-en és Linuxon feltételes töréspontokkal, naplóüzenetekkel, folyamathoz csatlakozással, visszafejtett forráskóddal és több programmal egyszerre.
---

# Hibakeresés .NET-programokban

Az OpenDevelop Windowson, macOS-en és Linuxon is végez hibakeresést .NET-programokban. Hibakeresője a [SharpDbg](https://github.com/MattParkerDev/sharpdbg), Matt Parker nyílt forráskódú, C#-ban írt projektje. Az OpenDevelop ennek [egy forkját](https://github.com/lextudio/sharpdbg) használja saját módosításokkal.

![Egy töréspontnál megállt program a változóival](../../manual/images/debugging.png)

## Mit tehet {#what-you-can-do}

- Megállhat egy sornál, csak egy feltétel teljesülésekor, vagy adott számú találat után. A töréspont üzenetet is írhat megállás nélkül.
- Lépkedhet, futtathat a kurzorig, és beállíthatja a következő futtatandó sort.
- Megnézheti a változókat, a figyelőkifejezéseket, a hívási vermet és a szálakat, és kiértékelhet egy kifejezést.
- Csatlakozhat egy már futó .NET-programhoz.
- Megnyithatja a visszafejtett forráskódot, ha egy kódtárnak nincsenek szimbólumai.
- Indíthat a `launchSettings.json` profiljaival.

## A megfelelő eszköz megtalálása {#jobs}

| Amit szeretne | Használja ezt |
|---|---|
| Látni az értékeket a kód olvasása közben | A program szünetel: az értékek az őket használó sorok után jelennek meg, a megváltozott érték pedig más színű |
| Csak akkor megállni, amikor számít | Töréspont feltétellel, találatszámmal, vagy olyan, amely egy másik töréspontra vár |
| Belenézni egy kódtárba a forrása nélkül | [Visszafejtett kód](decompiler.md), töréspontokkal |
| Követni egy már futó programot | **Hibakeresés > Csatlakozás folyamathoz** |
| Hibakeresés egy ügyfélben és a kiszolgálójában | [Több indítási projekt](../manual/several-projects.md) |
| Kideríteni, miért omlott össze egy program | **Hibakeresés > Memóriakép hibakeresése** |
| Egyetlen fájl hibakeresése | [C#-fájlok projekt nélkül](csharp-scripts.md) |
| Hibakeresés telefonon | [Android- és iOS-alkalmazások](mobile.md) |

Az első kettőhöz, a memóriaképhez és a visszafejtett kódhoz 6.0.0 vagy újabb verzió szükséges.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## A 6.0.0 újdonságai {#new-in-6-0-0}

A többségüket a 6.0.0 tesztverzióin, macOS-en próbáltam ki. Hogy mi működött és mi nem, azt a [Hibakeresés](../manual/debugging.md#more-debugger-windows) című lap mondja el. Linuxon csak az alapvető hibakeresést ellenőriztük.

- Több program egyidejű hibakeresése, például [több indítási projekté](../manual/several-projects.md).
- Megállás egy Blazor WebAssembly-lap kódjában, Chromium-alapú böngészőben.
- Egy [Aspire](../manual/aspire.md)-alkalmazás szolgáltatásainak hibakeresése az Aspire-kiegészítővel.

- További hibakeresőablakok: Automatikus változók, Feladatok, Párhuzamos vermek, Párhuzamos figyelés, Memória, Regiszterek, Visszafejtett gépi kód, Gyorsfigyelés és Veremkövetés-kezelő.
- Egy futó WPF-program élő vizuális fája.
- Érték módosítása hibakeresés közben a változóablakokban és az elemleírásban.
- Függvény-, ideiglenes és függő töréspontok, töréspontcsoportok, pillanatfelvételi pontok, a Step Into Specific, a Run to Click és a Force Run to Cursor parancs.
- Ismételt csatlakozás a legutóbbi programhoz az Újracsatlakozás a folyamathoz paranccsal.
- Kivételkártya a sor alatt, PerfTips, rögzített adattippek, valamint JSON- és képvizualizálók.
- Egy kódtár eredeti szimbólumai és forráskódja a visszafejtő előtt.
- Memóriakép megnyitása a **Hibakeresés > Memóriakép hibakeresése** paranccsal.
- [Hibakeresés forráskód nélküli kódban](../manual/debugging.md#decompiled-code): töréspontok és lépkedés egy visszafejtett kódtárban.

A parancsokat és billentyűparancsokat a kézikönyv [Hibakeresés](../manual/debugging.md) című lapja tartalmazza.

## Nem támogatott {#not-supported}

.NET Frameworkre készült programok.
