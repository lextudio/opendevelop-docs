# Projektek és megoldások

A **megoldás** az összetartozó projekteket fogja össze, a **projekt** pedig egyetlen programot vagy kódtárat állít elő. A **Projektek** panel mindkettőt faszerkezetben mutatja: a megoldást, a projektjeit, valamint az egyes projektek fájljait és függőségeit. Ha a panel nem látható, a **Nézet** menüből nyithatja meg.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Meglévő projekt megnyitása](walkthroughs/open-existing-project.md), [Munka több projekttel](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Megoldás megnyitása {#open-a-solution}

Válassza a **Fájl > Megnyitás > Projekt/megoldás** parancsot (Ctrl+Shift+O), és jelöljön ki egy megoldásfájlt (`.sln` vagy `.slnx`) vagy egy projektfájlt. A projektfájl saját megoldásban nyílik meg. Új létrehozásáról lásd: [Az első projekt](first-project.md).

### Amikor az OpenDevelop már meg van nyitva {#choose-a-window}

A 6.0.1-es verziótól: ha az OpenDevelopot megnyitandó fájlokkal újra elindítja, például egy fájlkezelőből vagy a parancssorból, megkérdezi, hogy **melyik ablakban** nyíljanak meg. Válassza ki valamelyik megnyitott ablakot vagy az **Új ablak** elemet, és kattintson az **OK** gombra. A **Mégse** semmit sem nyit meg. A megoldás, a projekt vagy a mappa mindig saját ablakban nyílik meg.

## A projekteknek SDK-stílusúnak kell lenniük {#sdk-style}

Az OpenDevelop csak az SDK-stílusú projekteket támogatja. Az ilyen projekt fájlja megnevez egy SDK-t, általában az első sorában:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

A régi projektfájlokban szerepel a `ToolsVersion`, maguk importálják az olyan fájlokat, mint a `Microsoft.CSharp.targets`, és minden forrásfájlt felsorolnak. Gyakran egy `packages.config` is van mellettük. Az ilyen projekt nem támogatott, akkor sem, ha egy része működni látszik. Előbb alakítsa át:

- **Eszközzel:** a Windowson futó Visual Studióban kérje meg a GitHub Copilot modernizációs ügynökét, hogy alakítsa át a projektjeit SDK-stílusúvá. A `packages.config` tartalmát is csomaghivatkozásokká alakítja. Lásd a Microsoft dokumentációjában: [SDK-stílusú átalakítás](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion). A régebbi .NET Upgrade Assistant elavult.
- **Kézzel:** hozzon létre egy ugyanolyan típusú új projektet, és adja hozzá a forrásfájljait, a csomagjait és a hivatkozásait. [A projektfájlt](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files) a Microsoft leírása ismerteti.

Az eszközt nem próbáltam ki.

A C++-projektek (`.vcxproj`) kivételt képeznek. Kiegészítő szükséges hozzájuk, és csak Windowson működnek. Lásd: [C++-projektek](cpp-projects.md).

## Mappa megnyitása {#open-a-folder}

A **Fájl > Megnyitás > Mappa megnyitása** parancs olyan mappát nyit meg, amelyhez nincs szükség megoldásra. A **Projektek** panelen ekkor a mappa fájljainak **Mappanézet** nézete látható, a `node_modules` nélkül, és ezt a panel címe is jelzi. A panel **Váltás a megoldások és az elérhető nézetek között** gombja a mappa és a benne talált megoldások között vált.

A Mappanézet követi azokat a fájlokat és mappákat, amelyeket más programok hoznak létre, neveznek át vagy törölnek, ezért nincs szükség a **Frissítés** parancsra. Ezt Apple-chipes macOS-en ellenőriztem, Windowson és Linuxon nem.

## Fájlalapú C#-alkalmazások {#file-based-apps}

Az IDE-ben működik az a `#:` direktívákat tartalmazó egyetlen `.cs` fájl, amelyet a `dotnet run` projekt nélkül futtat. Nyissa meg a mappáját, majd a fájlt: a szerkesztő ilyen programként elemzi. Az **Összeállítás > Fájlalapú alkalmazás összeállítása** parancs összeállítja, az **Összeállítás > Fájlalapú alkalmazás átalakítása projektté** parancs pedig projektet ír egy, a fájl melletti mappába, és megtartja a fájlt.

A fájlhoz nem kell direktíva: a felső szintű utasításokat vagy statikus `Main` metódust tartalmazó `.cs` fájl is működik, kivéve, ha a mappájában vagy egy feljebb lévő mappában C#-projekt (`.csproj` vagy `.shproj`) található. Ekkor a fájl ahhoz a projekthez tartozik.

| Művelet | Parancs |
|---|---|
| A fájl hibakeresése töréspontokkal | F5, vagy a szerkesztő helyi menüjében a **Fájlalapú alkalmazás hibakeresése** parancs |
| A fájl futtatása a **Terminál** panelen | Ctrl+F5 (macOS-en Alt+F5), vagy a szerkesztő helyi menüjében a **Fájlalapú alkalmazás futtatása** parancs |

A helyi menü két parancsa megnyitott mappa nélkül, illetve megnyitott megoldás mellett is működik. Ha meg van nyitva egy megoldás, az F5 a megoldást indítja el.

Megnyitott mappában az F5 és a Ctrl+F5 az aktív szerkesztőben lévő fájlt indítja el. Ha az a fájl önállóan nem futtatható, másik programot keresnek a mappában, például a legfelső szintjén lévő egyetlen ilyen `.cs` fájlt. Ha több is van, az OpenDevelop arra kéri, hogy nyissa meg a futtatandót.

Ha argumentumokat vagy környezeti változókat szeretne adni a programnak, válassza a **Hibakeresés > Fájlalapú alkalmazás indítási beállításai** parancsot. Ez megnyit egy fájlt a program mellett, például a `hello.cs` esetén a `hello.run.json` fájlt. Állítsa be benne a `commandLineArgs` értékét. Az F5 és a Ctrl+F5 ezt használja.

Ezt egy kis programmal próbáltam ki a 6.0.0 egyik tesztverziójában, Apple-chipes macOS-en: a töréspont, a változók és a kimenet működött. Az argumentumokat az IDE automatizálásán keresztül próbáltam ki. Windowson és Linuxon nem próbáltam ki.

## Node-projektek {#node-projects}

Az OpenDevelopban Node-projektek (`.nodeproj`) is vannak. A `package.json` fájlt tartalmazó mappában a **Váltás a megoldások és az elérhető nézetek között** gomb felkínálja egy ilyen projekt létrehozását.

Egy új projekt macOS-en betöltődik. Windowson és Linuxon nem ellenőriztem.

## Hozzáadás egy projekthez {#add-to-a-project}

A **Projekt** menü és a **Projektek** panel helyi menüje ugyanazokat a **Hozzáadás** parancsokat tartalmazza:

| Művelet | Parancs |
|---|---|
| Projekt létrehozása a megoldásban | **Hozzáadás > Új projekt** |
| Fájl, például osztály létrehozása sablonból | **Hozzáadás > Új elem** |
| Üres fájl vagy mappa létrehozása | **Hozzáadás > Új fájl**, **Hozzáadás > Új mappa** |
| Már létező fájl vagy mappa használata | **Hozzáadás > Meglévő fájl hozzáadása**, **Hozzáadás > Meglévő mappa hozzáadása** |

Egyes parancsok csak ott jelennek meg, ahol értelmük van. A **Hozzáadás > Új projekt** parancs például a megoldásnál érhető el.

A 6.0.1-es verziótól az **Hozzáadás > Új elem** párbeszédben **WPF-ablak**, **WPF felhasználói vezérlő**, **WPF-oldal** és **WPF-erőforrásszótár**, valamint **Windows-űrlap** és **Windows Forms felhasználói vezérlő** sablon is van, C# és Visual Basic nyelven. A lista elején állnak, és csak olyan projektben jelennek meg, amely WPF-et vagy Windows Formst használ (`UseWPF` vagy `UseWindowsForms`). Az új C#-fájl a projekt gyökérnévterét kapja, utána a mappái nevét.

Az új mappa azonnal megjelenik a panelen, a nevét pedig a sorában írhatja be, ugyanúgy, mint amikor [átnevez](#rename) valamit.

### Fájlok húzása, másolása és áthelyezése {#drop-and-paste}

Fájlokat az egérrel vagy a vágólappal is bevihet egy projektbe:

- **Az Intézőből vagy a Finderből:** húzzon fájlokat vagy mappákat a **Projektek** panel egyik projektjére, mappájára vagy fájljára, vagy másolja őket ott, és illessze be a panelen. Az OpenDevelop a projektbe másolja őket.
- **A panelen belül:** húzzon át egy fájlt egy másik mappába az áthelyezéshez. A másoláshoz tartsa lenyomva a Ctrl billentyűt. A másik projektbe húzott fájl másolódik.
- **A billentyűzettel:** a Ctrl+X, a Ctrl+C és a Ctrl+V működik a panelen.

Ha egy fájlt a projekt egy másik fájljára húz, az OpenDevelop megkérdezi, hová kerüljön. Az **A fájl alá** gomb ahhoz a fájlhoz rendeli, ahogyan a `Form1.Designer.cs` a `Form1.cs` fájlhoz tartozik. Az **A fájl mappájába** gomb a fájl mellé helyezi.

Az azonos nevű fájlt csak rákérdezés után cseréli le. Ha áthelyez, átnevez, másol, kizár, belefoglal vagy töröl egy űrlapot vagy ablakot, a tervező- és erőforrásfájljai is vele mennek.

A panel a projekt minden fájlját megjeleníti, például a Razor-lapokat, a stíluslapokat és a képeket is.

Ez a szakasz a forráskódon és a kibocsátási megjegyzéseken alapul. Nem próbáltam ki.

A panel követi azokat a fájlokat, amelyeket egy másik program hoz létre vagy töröl egy projektmappában. A jobb gombbal a panelre kattintva a **Frissítés** parancsot is választhatja, hogy újra betöltse a fát a lemezről.

### Fájl összeállítási módjának beállítása {#file-properties}

Jelöljön ki egy fájlt a **Projektek** panelen. A **Tulajdonságok** panelen a fájl következő beállításai érhetők el:

- Az **Összeállítási művelet** adja meg, mit tegyen az összeállítás a fájllal, például `Compile`, `Content`, `Resource` vagy `None`. A lista a projektben elérhető műveleteket tartalmazza.
- A **Másolás a kimeneti mappába** beállítás adja meg, hogy a fájl a program mellé másolódjon-e.
- Az **Egyéni eszköz** és az **Egyéni eszköz névtere** azt az eszközt nevezi meg, amely kódot készít a fájlból, mint a [szövegsablonok](text-templates.md) esetén.

A módosítás azonnal bekerül a projektfájlba. Ez nem vonatkozik a C++-projektekre. Ezt még nem próbáltam ki.

## Egy fájl típusainak és tagjainak megtekintése {#types-in-a-file}

A **Projektek** panelen kibonthatja egy projekt C#-fájljait. A fájl alatt a típusai, a típus alatt pedig a tagjai láthatók.

- Kattintson duplán egy típusra vagy tagra, hogy a fájl annál a sornál nyíljon meg. Az egyszeri kattintás csak kijelöli.
- Kattintson duplán magára a fájlra, hogy megnyissa, ahogy korábban is.
- Az Enter is megnyitja a kijelölt fájlt. Ezt a billentyűt még nem próbáltam ki.

A lista követi a szerkesztőt: ha módosítja a kódot, a lista egy pillanattal azután frissül, hogy abbahagyta a gépelést. A fájlt nem kell mentenie.

Az a kód, amelyet az `#if` a projekt aktuális konfigurációjában kihagy, nem szerepel a listában. A csak felső szintű utasításokat tartalmazó fájlban nincs megjeleníthető típus. Az összetartozó fájlok, például a `Form1.Designer.cs`, a fő fájljuk alatt maradnak, a típusok fölött.

Ezt osztályokkal, rekordokkal, enumokkal és interfészekkel próbáltam ki a 6.0.0 egyik tesztverziójában, Apple-chipes macOS-en, az IDE automatizálásán keresztül. Windowson az OpenDevelop fejlesztői próbálták ki. Lefordított szerelvényről lásd: [Típus vagy tag keresése](assemblies.md#find-a-type).

## Fájlok törlése {#delete}

Kattintson a jobb gombbal egy fájlra vagy mappára a **Projektek** panelen, és válassza a **Törlés** parancsot. Az első alkalommal az OpenDevelop azt is megkérdezi, hová kerüljenek a törölt fájlok: **Áthelyezés a Lomtárba** vagy **Végleges törlés**. A **Mégse** gomb semmit sem töröl, és a kérdés legközelebb újra megjelenik. macOS-en és Linuxon a Lomtár a rendszer Kukája.

Az OpenDevelop megjegyzi a válaszát. A módosításához használja a **Fájlok törlésekor a Lomtár használata** beállítást az **Eszközök > Beállítások > Általános > Betöltés/mentés** lapon. Ha a Lomtár nem fogad be egy fájlt, a fájl a helyén marad.

A Mappanézetben az **Átnevezés** és a **Törlés** parancs fájlokra működik. A mappák menüjében nincsenek ott.

A Delete billentyű ugyanezt teszi a kijelölt elemmel, akár több fájllal egyszerre is. Macen ez a „delete” feliratú billentyű. A mappa akkor is a panelen marad, ha az utolsó fájlját törli.

A panel eszköztárának **Összes fájl megjelenítése** gombja azokat a fájlokat is megjeleníti, amelyek nem tartoznak a projekthez. Ha hozzá szeretne adni egyet, kattintson rá a jobb gombbal, és válassza a **Belefoglalás a projektbe** parancsot. A gombot, valamint a Delete billentyű parancsát egy mappa utolsó fájljával a 6.0.0 egyik tesztverziójában próbáltam ki macOS-en, az IDE automatizálásán keresztül. Magát a billentyűt, több fájlt, illetve a **Belefoglalás a projektbe** parancsot nem próbáltam ki.

A menü **Törlés** parancsát Apple-chipes macOS-en próbáltam ki, Windowson és Linuxon nem.

## Hiányzó fájl eltávolítása {#missing-files}

Egy projekt megnevezhet olyan fájlt, amely már nincs a lemezen. Ha ki szeretné venni a projektből, kattintson rá a jobb gombbal a **Projektek** panelen, és válassza az **Eltávolítás** vagy az **Eltávolítás a projektből** parancsot. Az **Eltávolítás** parancsot macOS-en próbáltam ki.

## Hivatkozások és csomagok {#references-and-packages}

A **Projekt > Hivatkozás hozzáadása** parancs másik projektet vagy szerelvényt ad a kijelölt projekthez. A **Projekt > Csomagok kezelése** parancs NuGet-csomagokat telepít; lásd: [Összeállítás](building.md#packages).

## Az indítási projekt {#the-startup-project}

A futtatás és a hibakeresés az **indítási projektet** indítja el. Ha módosítani szeretné, kattintson a jobb gombbal egy projektre, és válassza a **Beállítás indítási projektként** parancsot. Ha a megoldásban egynél több program van, kattintson a jobb gombbal a megoldásra, és válassza az **Indítási projektek beállítása** parancsot.

Az F5 (hibakeresés) és a Ctrl+F5 (futtatás a hibakereső nélkül) mindig az indítási projektet indítja el, függetlenül attól, mi van kijelölve a **Projektek** panelen.

Windowson a Ctrl+F5 nyitva tartja a konzolos program ablakát, amíg le nem nyom egy billentyűt. Ezt nem próbáltam ki. macOS és Linux rendszeren a program a **Terminál** panelen fut, hacsak ki nem kapcsolja a **Konzolos programok futtatása a Terminál ablakban, amely fogadja a bemenetüket** beállítást az **Eszközök > Beállítások > Hibakeresés** lapon.

Az F5 minden olyan projektben hibakeresést végez, amelynek a művelete **Indítás**, nem csak az elsőben. A **Leállítás** parancs mindegyiket befejezi, az **Újraindítás** parancs pedig összeállítja és újra elindítja mindet. Lásd: [Hibakeresés több programban](debugging.md#debug-several-programs). Egy futtatáskor csak egy weblapon és egy Android-alkalmazásban végezhető hibakeresés; a többi lap a szokásos böngészőjében nyílik meg, a további Android-alkalmazás pedig a hibakereső nélkül fut. A Hibakeresés kimenet megnevezi azt a lapot, amelyen nincs hibakeresés.

Az F5 billentyűt és a **Leállítás** parancsot két konzolprojekttel próbáltam ki Apple-chipes macOS-en, az F5 és a Ctrl+F5 billentyűt pedig Windowson, kijelölt fájllal vagy megoldással, a 6.0.0 tesztverzióival. Az **Újraindítás** parancsot, a weblapokat és az Android-alkalmazásokat nem próbáltam ki.

Ugyanennek a menünek a **Projekt futtatása** és a **Projekt futtatása hibakereső nélkül** parancsa egyetlen projektet indít el, bármelyik is az indítási projekt.

## Dockerfile és Containerfile {#dockerfile-and-containerfile}

A `Dockerfile` vagy `Containerfile` nevű fájl a projekt fájljai közé tartozik. Más, kiterjesztés nélküli fájlok, például a `README` és a `Makefile`, nem.

Az a `Dockerfile`, amelyet az IDE-n kívül írtam egy konzolprojekt mappájába, magától megjelent.

## Megosztott projektek {#shared-projects}

A megosztott projekt (`.shproj`) olyan forrásfájlokat tartalmaz, amelyeket más projektek a sajátjukként fordítanak le. Nincs saját kimenete. Az OpenDevelop betölti: a fájljaival együtt megjelenik a **Projektek** panelen, és az a projekt, amely importálja a `.projitems` fájlját, összeállítja őket. Ezt macOS-en próbáltam ki egy konzolprojekttel; a fájlokat kézzel írtam, nem az IDE-ben hoztam létre.

## A projektfájl szerkesztése {#edit-the-project-file}

Kattintson a jobb gombbal egy projektre, és válassza a **Projektfájl szerkesztése** parancsot, hogy a `.csproj` fájlját a szerkesztőben módosítsa. A **Projekt > Projektbeállítások** parancs egy ablakban jeleníti meg a projekt beállításait; lásd: [Projekt beállításai](building.md#project-options). A kijelölt elem tulajdonságainak megtekintéséhez válassza a **Tulajdonságok** parancsot.

A 6.0.1-es verziótól, ha módosít egy olyan fájlt, amelyet egy projekt importál, például a `Directory.Build.props`, a `Directory.Build.targets` vagy a `Directory.Packages.props` fájlt, a módosítás újraindítás nélkül érvénybe lép. Ez az ilyen nevű új fájlokra, valamint a Git vagy egy másik szerkesztő által végzett módosításokra is érvényes. Az OpenDevelop akkor nézi meg ezeket a fájlokat, amikor visszatér az ablakához, amikor elmenti valamelyiket, és az IDE-ben futtatott Git-parancs után. A kívülről érkező módosításokhoz az **Eszközök > Beállítások > Általános > Betöltés/mentés** helyen lévő **A fájlok külső módosításainak észlelése** beállításnak bekapcsolva kell lennie, ahogy alapértelmezés szerint van.

## A fájlok megkeresése a lemezen {#find-the-files-on-disk}

Kattintson a jobb gombbal egy projektre vagy fájlra a következő parancsokhoz:

- A **Mappa megnyitása az Intézőben** parancs a fájlkezelőben mutatja meg a mappát. A 6.0.1-es verziótól macOS-en a neve **Mappa megnyitása a Finderben**, Linuxon pedig **Mappa megnyitása a fájlkezelőben**.
- A **Kimeneti mappa megnyitása** parancs megmutatja, hová írja az összeállítás a programot.
- A **Megnyitás a Terminálban** parancs terminált indít abban a mappában.

Az első két parancs a rendszer fájlkezelőjét használja. macOS-en és Linuxon nem próbáltam ki őket.

## Átnevezés {#rename}

Kattintson a jobb gombbal egy fájlra, mappára, projektre vagy megoldásmappára a **Projektek** panelen, és válassza az **Átnevezés** parancsot. Az F2 billentyű ugyanezt teszi a kijelölt elemmel, és a megoldást is átnevezheti. Ekkor a beállításfájlja is megkapja az új nevet.

Az új nevet a fa sorában írja be:

- A jelenlegi név ki van jelölve, fájlnál csak az első pont előtti része.
- Az Enter elfogadja az új nevet, ahogy a máshová kattintás is. Az Escape megtartja a régit.
- A nem használható név már gépelés közben meg van jelölve, az ok pedig alatta látható. Ilyenkor az Enter nem csinál semmit. Ha elhagyja a sort, a régi név marad, és az állapotsor megadja az okot.

Az ottani gépelést még nem próbáltam ki.

A szerkesztőben megnyitott fájl az új nevén is nyitva marad, a még nem mentett módosításokkal együtt. Ha egy másik fájlnak már ez a neve, semmi sem változik.

Csak a fájl kapja meg az új nevet. Ha egy osztályt az összes azt használó fájlban szeretne átnevezni, lásd: [a szerkesztő](editor.md#rename).

A 6.0.0 tesztverzióival átneveztem egy megoldást, egy fájlt, egy nem mentett módosításokat tartalmazó megnyitott fájlt és egy mappát Apple-chipes macOS-en, az IDE automatizálásán keresztül. Linuxon nem próbáltam ki.
