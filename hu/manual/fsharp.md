---
description: F# az OpenDevelopban. Kódkiegészítés, a fájlok sorrendje, C#-hivatkozások, F# Interactive, parancsfájlok, tesztek és hibakeresés, valamint ami nem működik.
---

# F#-projektek

Az OpenDevelop F#-projekteket nyit meg, szerkeszt, állít össze, futtat és vizsgál hibakereséssel. Az F#-támogatás vele együtt érkezik, és csak a .NET SDK szükséges hozzá. Ez a lap elmondja, mi működik és mi nem.

| Terület | Támogatás |
|---|---|
| Projektek és [sablonok](#create-a-project) | Igen |
| [A fájlok sorrendje](#file-order) | Igen, a **Projektek** panelen látható és módosítható |
| [Kódkiegészítés, hibák, navigáció, átnevezés](#edit-code) | Igen |
| [Hivatkozások C#-projektekre](#use-a-csharp-project) | Igen. A szerkesztő a C#-kód változásait összeállítás után látja |
| [Formázás](#format-code) | Fantomasszal, amelyet Önnek kell telepítenie |
| [F# Interactive](#interactive) | Igen |
| [Parancsfájlok (`.fsx`)](#scripts) | Részben: a többi F#-fájlhoz hasonlóan szerkeszthetők, és elküldhetők az F# Interactive-nak. Az F5 nem futtatja őket |
| [Egységtesztek](#test) | Igen, Microsoft.Testing.Platformmal |
| [Hibakeresés](#debug) | Igen. A kifejezések C#-ban írandók, [három F#-operátorral](#expressions) |
| [WPF-ablakok](vb-fsharp-desktop.md#events-in-an-f-window) | Igen, a tervezővel |
| Windows Forms-tervező | Nem. Az űrlapot kódban írja meg |
| Más csomagok [elemzői](#analyzers) | A szerkesztőben nem |
| [Típusszolgáltatók](#type-providers) | Valódival nem próbáltuk ki |
| F#-kód Hot Reloadja | Nem |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Ismerkedés az F# nyelvvel](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Projekt létrehozása {#create-a-project}

Válassza a **Fájl > Új > Megoldás** parancsot, és állítsa a nyelvmezőt F#-ra. A lista a .NET SDK-ból származik. Az SDK 11 a következő F#-sablonokat tartalmazza: **Console App**, **Osztálykönyvtár**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)**, valamint az xUnit, az NUnit és az MSTest tesztprojektjei. Az OpenAvalon [WPF- és Windows Forms-alkalmazást](vb-fsharp-desktop.md#templates) ad hozzá.

A projektbeállítások **Fordítás** lapja tartalmazza az F#-fordító beállításait, lásd: [Összeállítás](building.md#project-options).

## A fájlok sorrendje {#file-order}

Az F# a projekt fájljait a projektfájlban szereplő sorrendben fordítja le. Egy fájl csak azt használhatja, ami a fölötte lévő fájlokban van.

- A **Projektek** panel ebben a sorrendben sorolja fel a fájlokat.
- A módosításához kattintson a jobb gombbal egy fájlra, és válassza a **Fel** vagy a **Le** parancsot. A fájl átlép a szomszédján, és ha a szomszéd egy mappa, akkor a teljes mappán. A mappában lévő fájl a mappájában marad.
- Fájl létrehozásához kattintson a jobb gombbal a projektre, válassza a **Hozzáadás > Új elem** parancsot, majd az **F# Source File (.fs)** vagy az **F# Script (.fsx)** sablont.
- Az új fájl a mappája többi fájlja fölé kerül. Vigye lejjebb, ha szüksége van valamelyikre.

Ha egy másik fájlból származó név „not defined”, először a sorrendet nézze meg. A szerkesztő újraindítás nélkül követi az új sorrendet.

## Kód szerkesztése {#edit-code}

| Működik | Megjegyzések |
|---|---|
| Kódkiegészítés és paramétersúgó | C#-projektek és csomagok típusaira is. A magától megnyílt listában a Szóköz és az Enter semmit sem vesz át, amíg be nem ír egy betűt; a Tab igen |
| Hibák és figyelmeztetések gépelés közben | |
| Rámutatáskor megjelenő súgó | Egy név típusa, dokumentációja és szerelvénye |
| Ugrás a definícióra, a típusra vagy a megvalósításra | Az FSharp.Core-ba is |
| Hivatkozások keresése, kiemelés, átnevezés | Az F#-projekt összes fájljában |
| Egy függvény hívói | |
| Típusok a sorban, például `: float` egy név után | [Beágyazott tippek](editor.md#hints-while-you-read) |
| Összecsukás, valamint az `#if` által kihagyott kód elhalványítása | |
| A nem használt `open` sorok és nem használt nevek szürkén | |
| Villanykörte | Hozzáadja egy ismeretlen név `open` sorát, például `open System.Text` a `StringBuilder` esetében, vagy hasonlóra cseréli a nevet. Hozzáadja a `match` hiányzó eseteit, egy rekord hiányzó mezőit és egy illesztő tagjait. Eltávolítja a szükségtelen zárójeleket |
| Enter | Egy `=`, `->`, `then`, `do` vagy nyitó zárójelre végződő sor után a következő sor egy lépéssel beljebb kezdődik |

Az **Alapszimbólumok keresése** és a **Származtatott szimbólumok keresése** nem működik.

A szerkesztő F#-ismerete az OpenDevelopmal szállított FsAutoComplete nyelvi kiszolgálóból származik. Nem indul el, amíg a mappa [Korlátozott módban](workspace-trust.md) van.

## C#-projekt használata {#use-a-csharp-project}

Egy F#-projekt hivatkozhat C#-projektre. Egy F#-fájlban a kódkiegészítés, a rámutatáskor megjelenő súgó, a paramétersúgó és a hibajelzés ismeri a C#-típusokat. Az **Ugrás a definícióra** ilyen típuson vagy tagon megnyitja a megoldás C#-fájlját, és ugyanez működik Visual Basic-projektnél is. A **Belépés** is átmegy az F#-ból a C#-fájlba.

**Összeállítás a C#-kód módosítása után.** A szerkesztő a C#-projekt lefordított kódtárát olvassa. Egy új C#-metódus „not defined” az F#-fájlban, amíg össze nem állítja.

## Kód formázása {#format-code}

A **Szerkesztés > Formátum > Újraformázás** (Ctrl+K, Ctrl+D) parancshoz [Fantomas](https://fsprojects.github.io/fantomas/) szükséges, az F# formázója. Enélkül semmi sem változik, és egy üzenet felajánlja a telepítését. Saját maga is telepítheti egy megoldáshoz, a megoldás mappájában:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Ha minden megoldásban elérhetővé szeretné tenni, használja inkább a `dotnet tool install --global fantomas` parancsot. Az első módot kipróbáltam, a másodikat nem, és az üzenet gombjait sem.

## F# Interactive {#interactive}

A **Nézet > F# Interactive** a `dotnet fsi` programot nyitja meg a **Terminál** panelen. Jelöljön ki kódot egy F#-fájlban, és az Alt+Enter billentyűkombinációval futtassa ott. A részletek a [C# és F# Interactive](interactive.md) lapon találhatók.

Az F# Interactive nem ismeri a projektjét. Előbb töltse be, amire szüksége van:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Parancsfájlok {#scripts}

Az `.fsx` fájlnak van kódkiegészítése, rámutatáskor megjelenő súgója és hibajelölése projekten kívül is, az Alt+Enter pedig elküldi a sorait az F# Interactive-nak. Az F5 nem indítja el: a **Hibalista** panel azt írja, hogy az egyetlen fájlok nem támogatottak. A teljes parancsfájl futtatásához használja a **Terminál** panelt:

```bash
dotnet fsi script.fsx
```

Parancsfájlban nem állhat meg töréspontnál. Ehhez tegye a kódot konzolprojektbe. A C# itt többet tud: lásd: [Fájlalapú C#-alkalmazások](projects.md#file-based-apps).

## Tesztelés {#test}

Az **Egységtesztek** panel F#-pal ugyanúgy működik, mint C#-pal, ha a tesztprojekt [Microsoft.Testing.Platformot](unit-testing.md#microsoft-testing-platform) használ. Új projekthez válassza az **xUnit Test Project** sablont, és a beállításaiban az xUnit **v3** lehetőséget. A tesztek egy modul függvényei vagy egy osztály tagjai, a panel pedig úgy mutatja a neveket, ahogyan megírta őket, például:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

A modulnak adjon más nevet, mint a projektnek. xUnit v3 esetén a `Tests` projektben lévő `Tests` modul FS0247 hibával leállítja az összeállítást.

## Hibakeresés {#debug}

A [hibakeresés](debugging.md) ugyanúgy működik, mint C#-ban: töréspontok, függvénytöréspontok, naplóüzenetek, lépkedés, hívási verem, változó módosítása és kivételek. A helyi változók az F#-értékeket úgy mutatják, ahogyan az F# írja őket, például:

| Érték | Így jelenik meg |
|---|---|
| Rekord | `{ Name = "Ada" Age = 36 }`, alatta a mezőivel |
| Unió egy esete | `Circle 1.0` |
| Opció | `Some(Circle 1.0)` |
| Lista | `Length = 2` |

Egy függvényből való kilépés után a visszaadott értéket is látja.

### A kifejezéseket C#-ban írja {#expressions}

A **Figyelő**, a **Gyorsfigyelés**, a **Konzol** és a töréspontok feltételei C#-ot olvasnak, nem F#-ot. Három operátor az F# operátora, amíg a program F#-kódban szünetel:

| Operátor | Jelentés |
|---|---|
| `n = 2` | Összehasonlít, mint F#-ban. Az `n == 2` is működik |
| `n <> 2` | Nem egyenlő. Az `n != 2` is működik |
| `n <- 2` | Az `n` értékét 2-re állítja |

Minden mást C#-ban írjon:

| F# helyett | Írja ezt |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` vagy <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Egyéb korlátok {#debug-limits}

- `async` blokkban csak azokat az értékeket látja, amelyeket a blokk többi része még használ. `task` blokkban nézzen a `this` alá a **Helyi változók** panelen, vagy írja be a nevet a **Figyelő** panelen.
- A sorok végén megjelenő értékek, amelyek C#-ban szünetelő programnál láthatók, F#-ban hiányoznak.

## Elemzők {#analyzers}

A szerkesztő megjelöli a szükségtelen zárójeleket és az `#if` által kihagyott kódot. Nem tölt be F#-elemzőket csomagokból, például az FSharp.Analyzers SDK-val készülteket, és nincs beállítása további saját ellenőrzések bekapcsolására. Az `fsharp-analyzers` eszközt továbbra is futtathatja a **Terminál** panelen vagy az összeállításban; ezt nem próbáltam ki.

## Típusszolgáltatók {#type-providers}

A fordító és a nyelvi kiszolgáló is betölti a projekt által hivatkozott típusszolgáltatót. Valódit, például az FSharp.Datát, nem próbáltam ki, ezért nem tudom megmondani, mennyire működik vele a kódkiegészítés. A típusszolgáltató szerkesztés közben a csomag kódját futtatja. Ilyen projektet csak akkor nyisson meg, ha [megbízik benne](workspace-trust.md).

## Mit próbáltunk ki {#what-was-tried}

Apple-chipes macOS-en, .NET SDK 11-gyel, a 6.0.0 egyik tesztverziójának nyelvi kiszolgálójával és hibakeresőjével, de az IDE ablakán kívül: a lap szerkesztési, C#-projekt, formázási, hibakeresési és kifejezésekre vonatkozó részeit egy háromfájlos konzolalkalmazással és egy C#-kódtárral, valamint egy xUnit v3 tesztprojekt futtatásával. A projekt saját tesztjei lefedik a fájlok sorrendjét, a tesztek nevét, az F#-ból a C#- és Visual Basic-fájlokba vezető utat, a kiegészítési lista egy bejegyzését átvevő billentyűket és a kód F# Interactive-nak küldését .NET 10 és 11 alatt.

Az IDE ablakában Ubuntun, billentyűzettel és egérrel: kódkiegészítés, rámutatáskor megjelenő súgó, tippek és hibajelölések egy projektben és egy parancsfájlban, a villanykörte `open` sora, az **Ugrás a definícióra** F#-ban és egy C#-fájlba, hivatkozások keresése, átnevezés, fájl áthelyezése, a Fantomasról szóló üzenet, sor küldése az F# Interactive-nak, töréspont, helyi változók, összehasonlítások a **Figyelő** panelen, belépés a C#-ba, valamint xUnit v3 tesztek futtatása, hibakeresővel is. A villanykörte többi bejegyzése, a **Hozzáadás > Új elem** fájljai, a szürke nevek, az Enter utáni plusz behúzás és a `<-` újabbak a macOS-en végzett futtatásnál, és az ablakban nem próbáltuk ki őket. Az utolsó kettőt tesztek fedik le.
