---
title: 'Egyetlen C#-fájl futtatása és hibakeresése projekt nélkül'
description: Nyisson meg egy .cs fájlt, nyomja le az F5 billentyűt, és töréspontokkal együtt futni kezd. Nem kell projekt. C# és F# Interactive ablakokkal, Windowson, macOS-en és Linuxon.
---

# C#-fájlok projekt nélkül

Egy kis eszközhöz vagy gyors próbához nincs szükség sem megoldásra, sem projektre. Nyisson meg egy `.cs` fájlt az OpenDevelopban, és nyomja le az F5 billentyűt. A program elindul, és megáll a töréspontjainál.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Ez a lap a 6.0.0-s és újabb verziókról szól.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [C# egyetlen fájlban](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Fájl futtatása és hibakeresése {#run}

Nyissa meg a fájl mappáját, majd a fájlt.

| Teendő | Nyomja le |
|---|---|
| A fájl hibakeresése töréspontokkal és változókkal | F5 |
| Futtatás a **Terminál** panelen | Ctrl+F5 (macOS-en Alt+F5) |

A fájlnak felső szintű utasításokra vagy statikus `Main` metódusra van szüksége, és sem a mappájában, sem afölötti mappában nem lehet C#-projekt. Úgy fut, ahogyan a `dotnet run` futtat egy fájlt, ezért .NET SDK 10 vagy újabb szükséges.

### Argumentumok átadása {#arguments}

Válassza a **Hibakeresés > Fájlalapú alkalmazás indítási beállításai** parancsot. Az OpenDevelop a program mellé ír egy fájlt, például a `hello.cs` esetében `hello.run.json` néven, és megnyitja. Az argumentumokat a `commandLineArgs` mezőbe írja. Az F5 és a Ctrl+F5 is ezeket használja, ahogyan a `dotnet run` is.

### Mappa nélkül {#no-folder}

Megnyitott mappa nélkül, vagy ha megoldás van megnyitva, kattintson a jobb gombbal a szerkesztőben, és válassza a **Fájlalapú alkalmazás hibakeresése** vagy a **Fájlalapú alkalmazás futtatása** parancsot.

## Néhány sor kipróbálása {#interactive}

A **Nézet > C# Interactive** és a **Nézet > F# Interactive** parancs olyan ablakot nyit, amely beírás közben futtatja a kódot. A fájljában is maradhat: nyomja le az **Alt+Enter** billentyűkombinációt, és a kurzor sora az ablakban fut le. A következő sorhoz nyomja le újra.

```text
> var a = 20;
> a + 1
21
```

A parancsokat a [C# és F# Interactive](../manual/interactive.md) című lap tartalmazza.

## Melyiket használja {#choose}

| Amit szeretne | Használja ezt |
|---|---|
| Kipróbálni egy kifejezést vagy néhány sort | C# vagy F# Interactive |
| Kis programot írni, és töréspontoknál megállni | Egy `.cs` fájl és F5 |
| Több fájllal, tesztekkel vagy felhasználói felülettel dolgozni | [Projekt](../manual/first-project.md) |

Ha egy fájl kinövi magát, válassza az **Összeállítás > Fájlalapú alkalmazás átalakítása projektté** parancsot. Az OpenDevelop a fájl melletti mappába ír egy projektet, és a fájlt megtartja.

## Jó tudni {#good-to-know}

- A C# Interactive nem ismeri a projektjét és annak csomagjait.
- Az F#-nak van interaktív ablaka, de egyetlen F#-fájl nem indul el az F5 billentyűvel.
- A fenti programot törésponttal és argumentummal, valamint mindkét interaktív ablakot Apple-chipes macOS-en próbáltam ki, az IDE automatizálásán keresztül. A Windowst és a Linuxot nem próbáltam ki.

A részletek a kézikönyv [Fájlalapú C#-alkalmazások](../manual/projects.md#file-based-apps) részében találhatók. Következő lépés: [telepítse az OpenDevelopot](../manual/installation.md).
