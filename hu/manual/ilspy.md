# Az OpenDevelop használata az ILSpy helyett

Az [ILSpy](https://github.com/icsharpcode/ILSpy) a nyílt forráskódú .NET-visszafejtő. Az OpenDevelopban az IDE-n belül megvan a motorja és a funkcióinak többsége, így egy lefordított kódtárat másik program nélkül is tanulmányozhat.

Kezdje a [Szerelvény olvasása a forráskódja nélkül](assemblies.md) lappal: ez elmondja, hogyan lehet megnyitni egy szerelvényt, olvasni a kódját és menteni. Ez a lap az ILSpyból ismert funkciókról szól.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Betekintés kódba a forrása nélkül](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Mi költözött el a 6.0-ban {#moved}

A 6.0 előtt az OpenDevelop visszafejtőjének saját **Szerelvények** panelje volt. Most:

| Az ILSpyban és a 6.0 előtt | A 6.0.0-tól |
|---|---|
| A szerelvények fája | A **Projektek** panel. Minden szerelvény csak olvasható projekt |
| Névterek, típusok és tagok a fában | A **Projektek** panelen [a szerelvény alatt](assemblies.md#find-a-type) |
| Ős- és származtatott típusok a fában | Minden típus alatt. Valamint az **Alapszimbólumok keresése** és a **Származtatott szimbólumok keresése** a szerkesztő menüjében |
| **Metadata**, **Hivatkozások** és **Erőforrások** | A **Projektek** panelen a szerelvény alatt |
| Egy szerelvény menüje | A szerelvény menüje a **Projektek** panelen |
| A **Keresés** és az **Elemzés** panel | Ugyanezek a panelek |

A visszafejtő eszköztárán található a keresés, a szerelvénylisták, a nyelv, a C# verziója és a **Beállítások** gomb. Az **Ablak > Ablakelrendezés alkalmazása > Visszafejtő-elrendezés** a **Keresés** panelt a kód fölé, az **Elemzés** panelt alá helyezi.

## Keresés {#search}

Válassza a visszafejtő eszköztárának keresőgombját, és írjon be egy nevet. Egy előtag szűkíti a keresést:

| Előtag | Mit talál meg |
|---|---|
| `t:` | típusokat, például `t:JsonConvert` |
| `m:` | tagokat |
| `n:` | névtereket |
| `a:` | szerelvényeket |
| `c:` | állandókat |
| `/.../` | a reguláris kifejezésre illeszkedő neveket |
| `inassembly:` és `innamespace:` | csak az adott szerelvényben vagy névtérben |

Az utolsó sorhoz nem kell gépelnie: kattintson a jobb gombbal a kódban, és válassza a **Keresés korlátozása erre a szerelvényre** vagy a **Keresés korlátozása erre a névtérre** parancsot. Egy találatra duplán kattintva a projekt fájlja a megfelelő helyen nyílik meg.

A keresés a megnyitott szerelvényekre terjed ki. Ha egy szerelvény által használt kódtárakat is bele szeretné venni, kattintson a jobb gombbal a szerelvényre, és válassza a **Függőségek betöltése** parancsot.

## IL olvasása {#read-il}

Kattintson a jobb gombbal egy típusra vagy metódusra a kódban, és válassza az **IL megjelenítése** parancsot. Metódusnál az **IL megjelenítése C#-pal** a C#-utasításokat is az utasítások közé helyezi.

A visszafejtő eszköztárának nyelvlistájában is szerepel a **C#**, az **IL** és az **IL with C#**. Ez arra vonatkozik, amit a visszafejtő maga mutat; egy projekt fájljai C#-ban maradnak.

## Annak megkeresése, hol használnak valamit {#find-where-something-is-used}

Kattintson a jobb gombbal egy típusra vagy tagra a kódban, és válassza az **Elemzés** parancsot. Az **Elemzés** panel olyan csoportokat mutat, mint a **Used By**, a **Uses**, az **Implements** és az **Implemented By**; hogy melyeket, az a választásától függ. Nyisson meg egy csoportot a keresése futtatásához. A csoport ezután a találatok számát és az időt mutatja, például **Used By (3 in 57ms)**. Az a csoport, amely semmit sem talál, üres marad, és nem mutat számot.

Egy találatra duplán kattintva megnyílik a kód. Ha egy szimbólumot törölni szeretne a panelről, kattintson rá a jobb gombbal, és válassza az **Eltávolítás** parancsot.

## Metaadatok és erőforrások {#metadata}

Nyissa meg a szerelvényt a **Projektek** panelen. A **Metadata** a fájl fejléceit és tábláit tartalmazza, mindegyik rácsként nyílik meg. A **Hivatkozások** megmondja, melyik fájlból töltődött be az egyes kódtár. Az **Erőforrások** a beágyazott fájlokat tartalmazza.

A lefordított XAML-erőforrás (`.baml`) XAML-ként nyílik meg, macOS-en és Linuxon is. Ott a .NET SDK biztosítja a Microsoft WPF referenciaszerelvényeit, és első alkalommal letöltheti őket a NuGetről. Ehhez szükség van a .NET SDK-ra, de hálózatra nem: a referenciaszerelvények nélkül is megnyílik az XAML, csak több szóval, mint az eredeti.

Ha azt szeretné menteni, amit egy elem mutat, kattintson rá a jobb gombbal, és válassza a **Save Code...** parancsot. Több kijelölt hivatkozásnál a **Decompile to new tab** egy dokumentumban jeleníti meg őket.

Egy `.baml` erőforrás menüjének **Save Code...** parancsa a lefordított fájlt menti, nem az XAML-t. `.xaml` fájlokhoz mentse a szerelvényt projektként.

## További elemek egy szerelvény menüjében {#assembly-menu}

| Menüelem | Mit tesz |
|---|---|
| **Összehasonlítás ezzel** | Összehasonlítja a szerelvényt egy másik fájllal. Két megnyitott szerelvénynél jelölje ki mindkettőt, és válassza az **Összehasonlítás** parancsot |
| **Diagram létrehozása** | A típusok diagramját weblapként írja ki |
| **Hordozható PDB létrehozása** | Szimbólumokat ír egy olyan szerelvényhez, amelynek nincsenek |
| **PDB kiválasztása** | A kiválasztott PDB-t használja, és a helyi változók megkapják a neveit |
| **Célkeretrendszer beállítása** és **Célkeretrendszer visszaállítása** | Megadja, melyik keretrendszerhez keresse a szerelvény hivatkozásait |
| **Az összes csomagbejegyzés kibontása** | Az egyfájlos programban lévő fájlokat egy mappába írja. Az **Extract package entry** egyet ír ki |
| **Tartalmazó mappa megnyitása az Intézőben** és **Megnyitás a Terminálban** | A fájl mappájához visznek |
| **Újratöltés** | Újra beolvassa a fájlt, például egy összeállítás után |

## Szerelvénylisták és beállítások {#toolbar}

A szerelvénylista megnyitott szerelvények névvel ellátott halmaza. Válasszon egyet a visszafejtő eszköztárán, és az OpenDevelop bezárja a benne nem szereplő szerelvényeket. A **Szerelvénylisták kezelése** hozzáad és eltávolít listákat.

A **Beállítások** gomb az **Eszközök > Beállítások** **Visszafejtő** lapját nyitja meg.

## A visszafejtő beállításai {#options}

Az **Eszközök > Beállítások > Visszafejtő** lapon található a C# verziója és a visszafejtő minden kapcsolója, a funkciót bevezető C#-verzió szerinti csoportokban, amelyeket további csoportok követnek. A **Szűrő** mezőbe gépelve találhat meg egy kapcsolót. Az **Alapértelmezett értékek visszaállítása** a visszafejtő alapértelmezéseit írja a lapra, az **OK** pedig eltárolja őket. Az **OK** után a megnyitott szerelvények újra visszafejtődnek.

Az **Eszközök > Beállítások > Visszafejtő > Megjelenítés** tartalma:

- **Behúzás**: tabulátorok vagy szóközök, a tabulátor mérete és a behúzás mérete;
- **Visszafordítási nézet beállításai**: a hibakeresési szimbólumokból származó információk, a nyers eltolások és bájtok minden utasítás előtt, valamint a dekódolt egyéni attribútum-blobok;
- **Fanézet beállításai**: metaadat-tokenek, üres metaadattáblák és beágyazott névterek;
- **Egyéb beállítások**: a keresési eredmények rendezése illeszkedés szerint.

Az ILSpy sorszám-, sortörés- és hasonló beállításai nincsenek ott. A visszafejtett kód az IDE szerkesztőjében nyílik meg, amelynek saját beállításai vannak.

## A felület nyelvének kiválasztása {#language}

Az OpenDevelop a nyelvét a rendszeréből veszi; az **Eszközök > Beállítások** alatt is kiválaszthatja. A visszafejtő funkciói ezt követik. A fordítások gépiek, és anyanyelvi beszélő nem lektorálta őket.

## Nincs kipróbálva {#not-tried}

A funkciókat macOS-en és Linuxon próbáltam ki, többnyire az IDE automatizálásán keresztül. Nem próbáltuk ki: a szerelvénylisták gombjait és a metaadattáblákat Windowson.

## Lásd még {#see-also}

- [Szerelvény olvasása a forráskódja nélkül](assemblies.md)
- [Hibakeresés forráskód nélküli kódban](debugging.md#decompiled-code)
