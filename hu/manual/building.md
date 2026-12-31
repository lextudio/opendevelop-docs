# Összeállítás

## Összeállítási parancsok {#build-commands}

| Teendő | Parancs | Billentyűparancs |
|---|---|---|
| A módosítások fordítása | **Összeállítás > Megoldás összeállítása** | Ctrl+Shift+B (macOS-en Cmd+Shift+B) |
| Minden újrafordítása | **Összeállítás > Megoldás újbóli összeállítása** | Alt+F8 (macOS-en Option+F8) |
| Az összeállítási kimenet törlése | **Összeállítás > Megoldás tisztítása** | |
| Futó összeállítás leállítása | **Összeállítás > Összeállítás megszakítása** | |

Az **Összeállítás megszakítása** leállítja a `dotnet build` parancsot és mindazt, amit elindított. A parancsot ehhez a laphoz nem próbáltam ki.

Ha egy projekt ki van jelölve, az **Összeállítás** menüben a kizárólag arra a projektre vonatkozó parancsok is megjelennek: a Ctrl+B (macOS-en Cmd+B) összeállítja, az Alt+F9 (macOS-en Option+F9) újra összeállítja.

Az összeállítás annak a .NET SDK-nak az MSBuildjét használja, amely az **Eszközök > Beállítások > Általános > .NET SDK** lapon van kiválasztva. Ha egy projekt a .NET olyan verzióját célozza, amelyet ez az SDK nem támogat, válasszon másikat. Windowson helyette a Visual Studio MSBuildjével is összeállíthat, lásd: [Build Tools Windowson](installation.md#build-tools).

## Konfigurációk {#configurations}

Egy megoldásnak általában van egy Debug konfigurációja, amely a hibák megtalálásához a legjobb, és egy optimalizált Release konfigurációja. Az egyiket az **Összeállítás > Konfiguráció beállítása**, a platformot pedig az **Összeállítás > Platform beállítása** alatt választhatja ki. Hozzáadásukhoz vagy módosításukhoz válassza az **Összeállítás > Konfigurációk/platformok szerkesztése** parancsot.

## Hibák és kimenet {#errors-and-output}

A **Hibalista** panel a hibákat, figyelmeztetéseket és üzeneteket sorolja fel. Kattintson duplán egy bejegyzésre, hogy a kódhoz ugorjon. A **Kimenet** panel az összeállítás teljes szövegét tartalmazza; ha mást mutat, válassza az **Összeállítás** kategóriát. Ha egy panel nem látható, nyissa meg a **Nézet > Hibalista** vagy a **Nézet > Kimenet** paranccsal.

![A Hibalista panel egy hibát mutat a Program.cs fájlban](../../manual/images/error-list.png)

## Csomagok {#packages}

A **Projekt > Csomagok kezelése** NuGet-csomagokat keres, telepít, frissít és távolít el. Azt is megmutatja, mely csomagok elavultak vagy tartalmaznak ismert biztonsági rést. A **Projekt > Csomagok visszaállítása** letölti a projekt által már hivatkozott csomagokat; szükség esetén az összeállítás is ezt teszi.

A csomagok forrása az **Eszközök > Beállítások > Csomagkezelés > Csomagforrások** lapon állítható be. A lépéseket a [NuGet-csomagok](packages.md) lap ismerteti.

## Összeállítási beállítások {#build-options}

Az **Eszközök > Beállítások > Általános > Projektek és megoldások** lapon állítható be,

- hány projekt épül egyszerre;
- mennyi részletet ír az összeállítás a **Kimenet** panelre;
- mi épül fel egy program indítása előtt;
- leálljon-e az összeállítás az első meghiúsult projekt után.

Egy megoldás tartalmazhat olyan projekteket, amelyeket az OpenDevelop nem tudott betölteni. Az összeállítás kimenetének vége megnevezi őket, mert nem állították össze őket.

### Egy projekt beállításai {#project-options}

Egy-egy projekt beállításai a **Projekt > Projektbeállítások** alatt találhatók. Két lapja:

- **Fordítás**, C# és F# esetén: a fordító beállításai, például a feltételes szimbólumok és az optimalizálás. F# esetén a záróhívások, a nyelvi verzió, a nullázható referenciatípusok és egyéb kapcsolók is.
- **Szerelvényinformációk**, C# esetén: a programfájl címe, a cég, a szerzői jog, a verziók és egyéb adatai. Ha a projekt ezeket az értékeket a forráskódjában tartja, a lap ezt jelzi, és semmit sem módosít.

Minden lap az összeállítás által ténylegesen használt értékeket mutatja, a `Directory.Build.props` fájlból származókat is. A mentés csak a módosításait írja ki. Ezeket a lapokat még nem próbáltam ki.

## Ha egy összeállítás nem indul el {#if-a-build-does-not-start}

A Korlátozott módban lévő megoldás nem állítható össze. Ha meg szeretne bízni a mappájában, válassza az **Eszközök > Munkaterület-megbízhatóság** parancsot.
