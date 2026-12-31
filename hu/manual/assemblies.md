# Szerelvény olvasása a forráskódja nélkül {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

Az OpenDevelop C#-kódként jeleníti meg a lefordított .NET-programokat és -kódtárakat. Így megnézheti, hogyan működik egy Ön által használt kódtár, vagy belenézhet egy saját maga összeállított programba. A visszafejtő az [ILSpy](https://github.com/icsharpcode/ILSpy) motorja.

A szerelvény csak olvasható projektként nyílik meg a **Projektek** panelen. A korábbi verziók **Szerelvények** panelje megszűnt. A visszafejtő további funkcióiról, például az **Elemzés**, a metaadattáblák és az összehasonlítás funkcióról lásd: [Az OpenDevelop használata az ILSpy helyett](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Betekintés kódba a forrása nélkül](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Szerelvény megnyitása {#open-an-assembly}

1. Válassza a **Fájl > Megnyitás > Szerelvény** parancsot.
2. Jelöljön ki egy vagy több `.dll` vagy `.exe` fájlt, egy NuGet-csomagot (`.nupkg`) vagy egy egyetlen fájlként közzétett programot.

Ehhez nincs szükség megoldásra. Ha nyitva van egy, a szerelvény a projektjei mellett jelenik meg.

Egy csomag ugyanannak a kódtárnak több .NET-verzióhoz készült változatát is tartalmazhatja. Ilyenkor az OpenDevelop megkérdezi, mely szerelvényeket nyissa meg (**Megnyitandó szerelvények**), és a legújabb .NET-hez készült már ki van jelölve. Ha kettőt nyit meg közülük, mindkettőnek ugyanaz a neve a **Projektek** panelen; minden fájl első sorai megmondják, melyikből származik.

### Egyéb utak {#other-ways-in}

- A **Fájl > Megnyitás > Megnyitás futó folyamatból** parancs felsorolja a fiókja alatt futó .NET-programokat. Jelöljön ki egyet a szerelvényei megtekintéséhez, majd adja hozzá a kívántakat, vagy válassza a **Belépési szerelvény hozzáadása** parancsot.
- A **Fájl > Megnyitás > Szerelvény megnyitása a GAC-ból** parancs csak Windowson érhető el.
- Az **Ugrás a definícióra** egy kódtár típusán vagy tagján megnyitja annak kódját, ha nincs forrás.
- Hibakeresés közben nyisson meg egy forrás nélküli keretet. Lásd: [Hibakeresés forráskód nélküli kódban](debugging.md#decompiled-code).

A saját maga megnyitott szerelvények a következő indításkor újra megnyílnak. Azok, amelyeket az OpenDevelop egy definícióhoz nyitott meg, nem. Egy bezárásához kattintson rá a jobb gombbal a **Projektek** panelen, és válassza a **Bezárás** parancsot.

## Típus vagy tag keresése {#find-a-type}

Bontsa ki a szerelvényt a **Projektek** panelen a névterei megtekintéséhez. Bontson ki egy névteret a típusai, egy típust pedig a tagjai megtekintéséhez. Egy típusnak van **Base Types** (őstípusok) és, ha származhatnak belőle más típusok, **Derived Types** (származtatott típusok) csomópontja is.

- Kattintson egyszer egy típusra vagy tagra, és láthatja, melyik fájl tartalmazza a kódját. Megnyílik a **Forráskód** mappa, és egy keret jelöli a fájlt. Amire kattintott, kijelölve marad, és egyetlen fájl sem nyílik meg.
- Kattintson duplán egy típusra vagy tagra a kódja megnyitásához a megfelelő sornál.
- Kattintson rá a jobb gombbal, és válassza a **Megjelenítés a forráskódban** parancsot, hogy a panelen a fájlhoz ugorjon. Ugyanebben a menüben található az **Elemzés**, a **Decompile to new tab** és a **Save Code...** parancs.

A **Forráskód** mappa a szerelvény összes C#-fájlját tartalmazza, típusonként egyet, és eleinte zárva van. A szerkesztőben lévő fájl ott is meg van jelölve.

<a id="the-toolbar"></a>

## A kód olvasása {#read-the-code}

Nyisson meg egy típust vagy egy fájlt a **Forráskód** mappában. A fülén egy lakat látható, a név után pedig a **[visszafejtett]** felirat. A kódot olvashatja és másolhatja, de nem módosíthatja.

Az első sorok megmondják, honnan származik a kód: a szerelvény és a verziója, a fájl vagy a csomag, valamint a visszafejtő motor és az OpenDevelop verziója. Ha a szerelvénynek van PDB-je, a helyi változók megtartják a forrásban szereplő nevüket.

- Az **Ugrás a definícióra** és a **Hivatkozások keresése** ugyanúgy működik, mint a saját kódjában. A **Hivatkozások keresése** a kódja és egy megnyitott szerelvény között is, mindkét irányban működik.
- Az **Alapszimbólumok keresése** és a **Származtatott szimbólumok keresése** egy típus fölötti és alatti típusokat sorolja fel.
- A **Keresés a Microsoft Docsban** parancs a webböngészőben nyitja meg egy .NET-típus vagy -tag dokumentációját.
- Az **IL megjelenítése** egy típus vagy metódus [IL-kódját](ilspy.md#read-il) nyitja meg.

Ezek az elemek abban a menüben találhatók, amely egy névre a jobb gombbal kattintva nyílik meg. Az első alkalommal a menüből hiányozhat az **Ugrás a definícióra**, a **Hivatkozások keresése** és az utánuk következő két elem, mert az OpenDevelop még keresi a nevet. Nyissa meg újra a menüt.

## Mentés projektként {#save-as-a-project}

Kattintson a jobb gombbal a szerelvényre a **Projektek** panelen, válassza a **Mentés C#-projektként** parancsot, majd jelöljön ki egy mappát. Az OpenDevelop a szerelvény nevével hoz létre benne egy mappát. Ha az a mappa már létezik és nem üres, semmit sem ment. Több szerelvény együttes mentéséhez jelölje ki őket, és válassza a **Mentés megoldásként** parancsot.

Egy üzenet jelzi, hány részt nem sikerült visszafejteni. Az erőforrásokat is menti, a lefordított XAML pedig újra `.xaml` fájl lesz.

A mentett kód kiindulópont, és lehet, hogy módosítás nélkül nem állítható össze. Egy .NET Standard-kódtár projektje a számítógépén lévő .NET-futtatókörnyezet fájljaira hivatkozhat. Ha nem állítható össze, cserélje le ezeket a hivatkozásokat a kódtár által használt NuGet-csomagokra.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Beállítások {#options}

Az **Eszközök > Beállítások > Visszafejtő** lapon állítható be a C# verziója és a kód stílusa. Az **OK** után a megnyitott szerelvények újra visszafejtődnek. Lásd: [a visszafejtő beállításai](ilspy.md#options).

Törölje a **Szimbólumok nélküli kód visszafejtése hibakereséskor** jelölést, ha hibakeresési munkamenet közben nem szeretne visszafejtett kódot.

## Kipróbáltuk és nem próbáltuk ki {#tried-and-not-tried}

Ezeket a lépéseket macOS-en és Linuxon próbáltam ki a Newtonsoft.Jsonnal, a Seriloggal, a .NET kódtáraival és saját programjaimmal, többnyire az IDE automatizálásán keresztül. Windowson a fejlesztők a GAC-ból és futó folyamatból való megnyitást próbálták ki.

A **Projektek** panel típusait és tagjait a Newtonsoft.Jsonnal a 6.0.0 egyik tesztverziójában, macOS-en próbáltam ki az automatizáláson keresztül, nem valódi egérrel.
