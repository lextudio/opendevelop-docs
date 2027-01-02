# Extra kiegészítők (előzetes)

A [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) tárház olyan kiegészítőket tesz közzé, amelyek nem részei az OpenDevelop csomagnak. Amikor szüksége van rájuk, telepítse őket a **Kiegészítőkezelőből**.

> **Kevésbé stabil, kevesebb támogatás.** Ezek a kiegészítők kevésbé stabilak, mint az OpenDevelopmal szállított kiegészítők. Kevesebb támogatást is kapnak. Számítson hiányzó részekre, lefordítatlan feliratokra és olyan funkciókra, amelyek nem működnek minden platformon. A problémákat az [OpenDevelop hibajegyei között](https://github.com/lextudio/OpenDevelop/issues) jelentse.

## Telepítés {#install-them}

Az OpenDevelop 6.0 alapból megbízik a `lextudio/opendevelop-addins` tárházban. Kiegészítői az **Eszközök > Kiegészítőkezelő** **Elérhető** listájában szerepelnek. A tárház GitHub-kiadásaiból származnak `.odaddin` fájlként.

1. Nyissa meg az **Eszközök > Kiegészítőkezelő** ablakot.
2. Jelöljön ki egy kiegészítőt az **Elérhető** listában, és válassza a **Telepítés** parancsot. Nem jelenik meg megerősítő párbeszédpanel.
3. Indítsa újra az OpenDevelopot. A kiegészítő az újraindítás után töltődik be.

A kezelő a tárház legújabb kiadását kínálja fel. Ha még egy régebbit mutat, vagy nem mutat egy új kiegészítőt, válassza a **Frissítés** gombot: a lista egy korábbi látogatásból is származhat.

A jelenlegi kiadás a `v6.0.2`, és az OpenDevelop 6.0.0-s és újabb verzióival működik. Kilenc kiegészítőt ad hozzá: Python, PowerShell, a Firefox-hibakereső, a .NET MAUI-tervező, Aspire, Azure Functions, AWS Lambda, Google Cloud és Copilot CLI for Chat. A többi kiegészítő ugyanaz, mint a `v6.0.1`-ben. A [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) és a [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) kiadási megjegyzései felsorolják a változásokat és az ismert problémákat.

Az a kiegészítő, amely nem támogatja az Ön rendszerét, nem települ. macOS-en a **C++ Binding** ezt írja: "Cpp Binding cannot be installed here: it supports only windows, and this is macos." A **File Type Registerer** sem települ macOS-en.

A `v6.0.2` 29 kiegészítője együtt körülbelül 330 MB letöltés. Ebből az Uno- és WinUI-tervező 117 MB, a .NET MAUI-tervező 87 MB, a Stride Game Studio pedig 70 MB.

## A kiegészítők {#the-addins}

A `v6.0.1` 14 kiegészítőjét telepítettem az OpenDevelop 6.0.1-be macOS-en (Apple-chip): mindet, kivéve a következőket: Profiler, Kódlefedettség, Container Manager, File Type Registerer, Stride Game Studio és C++ Binding. Mindegyik betöltődött. Ahol az utolsó oszlop a `v6.0.1`-et nevezi meg, ott azzal láttam. A többi korábbi tesztösszeállításokból és kiadásjelöltekből származik, macOS-ről, ha nincs más rendszer megnevezve. Windowson a fejlesztők a `v6.0.0-rc12` kiadás három kiegészítőjét telepítették a Kiegészítőkezelővel, a 6.0.0 egy késői tesztverziójában: a C++ Binding, a Reporting és a Workflow Designer kiegészítőt. Mindhárom betöltődött. A többi kissé régebbi összeállításai is betöltődtek ott. Ubuntun a fejlesztők a Kiegészítőkezelővel telepítették a Workflow Designert és a Code Coverage-et: a Workflow Designert használták is, a lebegő ablak fölött megnyíló párbeszédpaneljeivel együtt, a Code Coverage csak betöltődött.

| Kiegészítő | Mit tesz | Hol található | Mit tapasztaltunk |
|---|---|---|---|
| [Python](python.md) | Kiegészítés, futtatás, hibakeresés és tesztek Pythonhoz | Nyisson meg egy `.py` fájlt | Színezés és a ty-ra vonatkozó üzenet |
| [PowerShell](powershell.md) | Kiegészítés, parancsfájlok futtatása és hibakeresése | Nyisson meg egy `.ps1` fájlt | A kiegészítés működik |
| [Firefox-hibakereső](web-projects.md#debug-in-firefox) | Oldalak hibakeresése Firefoxban | `firefox` típusú `launch.json` konfiguráció | Egy mappához felkínálja |
| [.NET MAUI-tervező](maui-designer.md) | MAUI-oldalakat tervez | Nyisson meg egy MAUI `.xaml` fájlt | Működik, hiányosságokkal |
| [Copilot CLI for Chat](chat.md#github-copilot) | A GitHub Copilotot adja a Csevegéshez | **Nézet > Csevegés** | Szerepel az ügynökök között |
| HTTP Client | Kéréseket küld `.http` fájlokból | **Eszközök > HTTP Client** | Működik |
| Resource Editor | `.resx` fájlokat szerkeszt | Nyisson meg egy `.resx` fájlt | Működik |
| Reguláris kifejezések eszköztára | Reguláris kifejezéseket tesztel | **Eszközök > Reguláris kifejezések eszköztára** | Működik |
| [Hex Editor](#hex-editor) | Bináris fájlokat hexadecimálisan mutat | **Megnyitás ezzel...** egy fájlon a **Projektek** panelen | Működik |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Windows Workflow Foundation (CoreWF) tevékenységeket tervez | Nyisson meg egy munkafolyamat-`.xaml` fájlt | Működik |
| MewUI Designer | Aprillz.MewUI-ablakokat tervez | Nyisson meg egy `.mxaml` fájlt | Működik |
| [GTK Designer](#gtk-designer) | GTK 4-ablakokat tervez | Nyisson meg egy GTK 4-es `.ui` fájlt | Windowson működik; a `v6.0.1` macOS-en is |
| [Uno- és WinUI-tervező](#uno-and-winui-designer) | XAML-t tervez Uno Platformhoz és WinUI-hoz | Nyissa meg egy ilyen projekt `.xaml` fájlját | Új a `v6.0.1`-ben |
| Osztálydiagram | Egy projekt típusait rajzolja ki | **Osztálydiagram** a projekt helyi menüjében | Működik, hiányosságokkal |
| Profiler | CPU- és memóriafoglalási profilokat rögzít | **Elemzés > Profilozó** | Működik, hiányosságokkal |
| Kódlefedettség | Megmutatja, mely kódot futtatták a tesztek | **Elemzés > Teszt > Az összes teszt futtatása kódlefedettséggel** | Működik, hiányosságokkal |
| Container Manager | Tárolókat és rendszerképeket sorol fel | **Nézet > Tárolók** | Részben |
| [Google Cloud](google-cloud.md) | Megmutatja a `gcloud` állapotát, a Cloud Run-szolgáltatásokat és -naplókat, és Cloud Runra telepít | **Eszközök > Google Cloud...** | Megnyílik |
| [AWS Lambda](aws-lambda.md) | Megmutatja az `aws` állapotát, a Lambda-függvényeket és -naplókat, és Lambdára telepít | **Eszközök > AWS Lambda...** | Megnyílik |
| [Azure Functions](azure-functions.md) | Azure Functions-projekteket hoz létre és futtat helyben | **Eszközök > Azure Functions...** | Megnyílik |
| [Aspire](aspire.md) | Aspire-alkalmazásokat hoz létre, futtatja az AppHostot, és csatlakoztatja a hibakeresőt | **Eszközök > Aspire...** | Működik, hiányosságokkal |
| Adatbázis-kezelő | Adatbázis-kapcsolatokat böngész | **Nézet > Adatbázis-kezelő** | A panel megnyílik |
| Code Quality | Szerelvények függőségi mátrixait mutatja | **Elemzés > Kódminőség elemzése** | Megnyílik |
| Icon Editor | `.ico` fájlokat szerkeszt | Nyisson meg egy `.ico` fájlt | Windowson működik; a `v6.0.1` macOS-en is megjelenít egy ikont |
| AddIn Scout | A betöltött AddIn-fát böngészi | **Eszközök > AddIn Scout** | A `v6.0.1`-ben működik |
| File Type Registerer | Regisztrálja az OpenDevelop fájltípusait | **Eszközök > Beállítások > Általános > Fájlformátumok társítása** | Csak Windows |
| [Reporting](#report-designer) | Jelentéseket tervez | Nyisson meg egy `.srd` fájlt | Windowson működik, hiányosságokkal; a `v6.0.1` macOS-en is megnyit egyet |
| [Stride Game Studio](#stride-game-studio) | A Stride eszköz- és jelenetszerkesztőit futtatja | Nyissa meg egy Stride-játék `.sdpkg` fájlját | Működik, hiányosságokkal |
| [C++ Binding](cpp-projects.md) | C++-projekteket nyit meg és állít össze | Nyisson meg egy `.vcxproj` fájlt | Windowson működik, hiányosságokkal. Csak Windows |

A `v6.0.2`-ben újonnan megjelent kilenc kiegészítő mindegyikét a fejlesztők a Kiegészítőkezelővel telepítették az OpenDevelop 6.0.2-be Ubuntun (ARM64). Mindegyik megjelent a listában, és betöltődött. Az utolsó oszlop azt mondja meg, mit tapasztaltak ott. A kiegészítők oldalai többet is írnak.

## Megjegyzések kiegészítőnként {#notes-per-addin}

### HTTP Client {#http-client}

A `.http` fájlok szintaxisszínezést kapnak. Vigye a kurzort egy kérésre, és válassza az **Eszközök > HTTP Client > Send HTTP Request** parancsot, vagy ugyanezt a parancsot a jobb gombos menüben. A válasz új dokumentumban nyílik meg az állapotsorral, a fejlécekkel és a törzzsel.

A kiegészítő minden parancsa az **Eszközök > HTTP Client** menüben található.

Ez jól működik ASP.NET Core-projekttel. A `webapi` sablon létrehozza az `Api.http` fájlt egy `GET {{Api_HostAddress}}/weatherforecast/` kéréssel:

1. Futtassa a projektet a **Projekt futtatása hibakereső nélkül** paranccsal. A Kimenet ablak megjeleníti a címet, például `Now listening on: http://localhost:5104`. Az `Api.http` fájl tetején lévő `@Api_HostAddress` ugyanezt a címet tartalmazza.
2. Vigye a kurzort a `GET` sorra, és küldje el. A válasz `HTTP/1.1 200 OK` állapotot és a JSON-előrejelzést mutatja.

A válaszdokumentum módosítatlanként nyílik meg, ezért az **Összes mentése** és az összeállítások nem kérik a mentését.

A sikertelen kérés hibaablakot mutat az okkal, például „Request failed: Connection refused (127.0.0.1:18766)”. A bezáráshoz válassza a **Folytatás** gombot.

### Resource Editor {#resource-editor}

Minden erőforrásnak megmutatja a **Név**, **Típus**, **Tartalom** és **Megjegyzés** adatát, egy **Szűrő** mezővel.

### Hex Editor {#hex-editor}

A bináris fájl a szövegszerkesztőben nyílik meg. Ha hexadecimálisan szeretné látni, kattintson rá a jobb gombbal a **Projektek** panelen, válassza a **Megnyitás ezzel...** parancsot, majd a **Hex editor** lehetőséget.

A hexaszerkesztő az eltolást, a bájtokat és a szöveget mutatja, soronként 16 bájtot, `0`-tól `F`-ig terjedő oszlopfeliratokkal. Ha a szerkesztő keskeny, egy vízszintes görgetősáv mozgatja a bájtokat és a szöveget, az eltolás oszlopa pedig a helyén marad.

A szövegoszlop bájtonként egy karaktert mutat: a nyomtatható ASCII-karaktereket változatlanul, minden más bájtot pontként.

Húzza az egeret a bájtok fölött bármelyik oszlopban a kijelölésükhöz. A kijelölés abban az oszlopban kiemelve, a másikban körvonalazva jelenik meg. Egy bájtra kattintva a kurzor rákerül, a másik oszlopban pedig pontozott keret jelöli ugyanazt a bájtot. Mindkettő görgetett nézetben is működik. A bájtok másolását nem próbáltuk ki.

### Workflow Designer és MewUI Designer {#workflow-designer-and-mewui-designer}

Mindkettő egy **Tervezés** és egy forrásnézettel nyílik meg egymás mellett, valamint egy eszközkészlettel.

- **Workflow Designer:** Hozzon létre munkafolyamatot az egyik sablonjából, vagy nyisson meg olyan `.xaml` fájlt, amelyben van egy. Konzolprojektben a `v6.0.1` eszközkészlete 43 tevékenységet sorol fel, az állapotsor pedig a munkafolyamat tevékenységeinek számát jelzi.
- **MewUI Designer:** az előnézet megrajzolja az ablakot.

A `v6.0.1`-gyel macOS-en a sablonból hozzáadtam egy munkafolyamatot egy konzolprojekthez, hozzáadtam egy **WriteLine** tevékenységet, és a végéig lefuttattam. Egy `.mxaml` fájlt is megnyitottam.

**Hiba keresése egy munkafolyamatban.** Jelöljön ki egy tevékenységet, válassza a terv fölötti **Töréspont** gombot (Ctrl+E, B), majd a **Futtatás** gombot. A mellettük lévő gombok a továbblépést szolgálják:

| Gomb | Mit tesz | Billentyűk |
|---|---|---|
| **Folytatás** | A következő töréspontig fut | Ctrl+E, D |
| **Step** | A következő tevékenységre lép, akár egy belsőre is | Ctrl+E, S |
| **Átlépés** | Ugyanazon a szinten lévő következő tevékenységre lép, a belsőket megállás nélkül futtatja | |
| **Kilépés** | Addig fut, amíg el nem hagyja az ezt körülvevő tevékenységet | |

A töréspont a tevékenysége futása előtt állít meg, és a tevékenységgel marad, amikor módosítja a munkafolyamatot. A folyamatábra össze nem kötött lépései is megjelennek. A fejlesztők Windowson, a `v6.0.0-rc12` kiadással próbáltak ki egy töréspontot és az **Átlépés** gombot. A többi gomb és a bekezdés többi része a kiadási megjegyzések és a forráskód alapján szerepel.

A tervnézet azt a tevékenységet mutatja, amelynél a futás megáll.

A munkafolyamatot futtató motor Andrei Oros [Rehosted Workflow Designer](/hu/openavalon/showcase#rehosted-workflow-designer) projektjéből származik.

### GTK Designer {#gtk-designer}

Egy **Tervezés** lapot ad a GTK 4-hez készült `.ui` fájlokhoz. A GTK 3-as fájlok csak a szövegszerkesztőben nyílnak meg. A számítógépén telepítve kell lennie a GTK 4-nek.

Az az objektum, amelyet a tervezőben átnevez, a kódban is megkapja az új nevet, és a **Visszavonás** mindkettőt visszavonja. A fejlesztők Windowson megnyitottak egy ablakot a tervezővel. Én nem próbáltam ki.

Miközben egy vezérlőt húz egy box konténeren belül, egy vonal mutatja, hová kerül. Ehhez OpenDevelop 6.0.1 szükséges.

### Uno- és WinUI-tervező {#uno-and-winui-designer}

Ez az XAML-tervező Uno Platform-projektekhez Windowson, macOS-en és Linuxon, valamint WinUI-projektekhez Windowson, Hot Reload funkcióval. Építse fel a projektet, mielőtt megnyitja az XAML-jét. A WinUI-projekt előnézete mindig világos. Az **Eszközök > Beállítások** alatt tartsa meg a Surface gazdafolyamatot, amely az alapértelmezett: a Microsoft WinUI gazdafolyamat nem része a kiegészítőnek. Ezt a kiegészítőt telepítettem, de nem nyitottam meg vele projektet.

### Jelentéstervező {#report-designer}

A **Reporting** kiegészítő jelentéseket tervez, amelyek `.srd` fájlok. Üres jelentés létrehozásához válassza a **Fájl > Új > Fájl** parancsot, és keressen rá a `report` szóra. A jelentésnek három lapja van: a terv, az XML-je az **XmlView** lapon, és egy előnézet a **WpfPreview** lapon.

Egérrel dolgozhat:

- **Elem hozzáadása:** húzza az **Eszközkészlet** panelről egy szakaszra, vagy jelölje ki ott, és rajzolja meg. Elérhető elemek: `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` és `Image`.
- **Módosítás:** helyezze át, akár másik szakaszba is, vagy húzza a fogantyúit. Több elem kijelöléséhez rajzoljon köréjük keretet. A **Tulajdonságok** panel a közös tulajdonságaikat mutatja.
- **További parancsok:** kattintson a jobb gombbal egy elemre a **Kivágás**, a **Másolás**, a **Beillesztés**, a **Törlés** és a **Kód megjelenítése** parancshoz. Egy szakasz üres helyén csak a **Beillesztés** érhető el. Maguk a szakaszok nem törölhetők.

A SharpDevelop 4 jelentése mentéskor megtartja, amit ez a tervező nem ismer.

A **csoportok és a rendezés** a **Tulajdonságok** panelen vagy egy párbeszédablakban szerkeszthetők. Az előnézet mintasorokat mutat, nem az adatbázisa adatait, és PDF-be exportál.

Ami esetleg nem úgy működik, ahogy várná:

- Az oldal láblécében lévő `sum()` a jelentés összes sorát adja össze, nem az oldal sorait, ahogy a SharpDevelop 4-ben is.
- A 200 karakternél hosszabb szövegű elem törlése meghiúsulhat.
- A **Fájl > Megnyitás** billentyűparancsa, a Ctrl+O, nem tesz semmit, amíg a terv van fókuszban. Előbb kattintson egy másik panelre.

A `v6.0.1`-gyel macOS-en megnyitottam a tervezőben egy sablonból készített jelentést. Nem szerkesztettem.

A többit a fejlesztők Windowson, az OpenDevelop és a kiegészítő saját összeállításaival próbálták ki. A `v6.0.0-rc12` kiadással áthelyeztek egy elemet, mentették a jelentést, és megnyitották a jobb gombos menüt. A lista utolsó két pontját ezzel a kiadással figyelték meg.

### Stride Game Studio {#stride-game-studio}

Az OpenDevelop fejlesztői a `v6.0.0-rc9` kiadással macOS-en nyitottak meg jeleneteket. Egyszerre csak egy Stride-játék lehet megnyitva.

A Stride régebbi verziójával készült játék frissítést igényel, például 4.3-ról 4.4-re. Az OpenDevelop előbb megkérdezi, és felsorolja a változásokat:

- A **Kihagyás** semmit sem módosít. A játék nem nyílik meg.
- Az **Upgrade** módosítja a projektet, és megnyitja a játékot. Az eredeti projektfájlt a játék mellett, egy az időpontot tartalmazó `.stride-backup-` mappában őrzi meg.

A frissítés tönkreteheti az eszközöket, ezért előtte véglegesítse (commit) vagy másolja le a játékot. A **Kihagyás** után indítsa újra az OpenDevelopot: a `v6.0.0-rc9` kiadásban addig egyetlen Stride-játék sem nyílik meg, noha az üzenet azt írja, hogy bezárhatja a fájlt, és újra megnyithatja.

Mindkét választ egy kis, eszközök nélküli játékkal próbáltam ki az OpenDevelop 6.0.0 egyik tesztverziójában, Apple-chipes macOS-en.

### Osztálydiagram {#class-diagram}

Válassza az **Osztálydiagram** parancsot egy projekt helyi menüjében a **Projektek** panelen. Ez létrehozza a `<project>.cd` fájlt, és kirajzolja a projekt típusait. Az állapotsor megszámolja a típusokat és a kapcsolataikat.

Azok a tulajdonságok, amelyeket egy `record` az elsődleges konstruktorában deklarál, nem jelennek meg. Csak a rekord törzsében lévő tulajdonságok látszanak.

### Profiler {#profiler}

Az **Elemzés > Profilozó > Az aktuális projekt profilozása (CPU)** parancs elindítja az indítási projektet, és egy kis ablakot mutat „Collecting samples...” felirattal. Használja a programot, majd válassza a **Leállítás és jelentés megjelenítése** parancsot. A jelentés `cpu.nettrace` néven nyílik meg egy idővonallal és egy **Hívásfa** nézettel. A fájljai a megoldás `.od/profiling` mappájában tárolódnak.

ASP.NET Core-projektnél a hívásfa nagy része a `dotnet run` folyamat (`Microsoft.DotNet.Cli...`) volt, nem a webalkalmazás. A profilozót konzol- vagy asztali projekttel nem próbáltuk ki.

### Kódlefedettség {#code-coverage}

Az **Elemzés > Teszt > Az összes teszt futtatása kódlefedettséggel** parancs összeállítja a teszteket, AltCoverrel futtatja őket, és megnyitja a **Kódlefedettség** panelt.

Az `xunit` sablonból készített xUnit-projekttel a panel a tesztkeretrendszer szerelvényeit (`xunit.core`, `Microsoft.TestPlatform...`) sorolta fel, és egyik kódjukat sem jelezte meglátogatottnak. A sablonban nincs tesztelt projekt. Külön tesztelt projekt lefedettségét nem próbáltuk ki.

### Container Manager {#container-manager}

A **Tárolók** panel megtalálta az Apple `container` parancssori eszközét, megmutatta a verzióját és egy számot, például „1 containers (1 running), 8 images”. Maga a lista üres maradt. Az **Eszközök > Container Manager...** parancsot nem próbáltuk ki.

A kiegészítő a Dockerfile-okat is színezi. Lásd: [Dockerfile-kiemelés és -kódkiegészítés](dockerfile.md).

**.NET-projekt hibakeresése tárolóban.** Ezt nem próbáltam ki. A projektnek .NET 10-et vagy újabbat kell céloznia.

- A projekt helyi menüjében az **Add Container Launch Profile** parancs egy `"commandName": "Docker"` beállítású indítási profilt ír. Ezzel a profillal az F5 új Linux-tárolóban végez hibakeresést a projektben, a Ctrl+F5 pedig ott futtatja. A tároló a program befejeződésekor törlődik.
- A tárolók listájában az **Attach Debugger** egy futó tárolóban lévő .NET-programhoz csatlakoztatja a hibakeresőt.
- A C# [Hot Reload](debugging.md#change-code-while-it-runs) tárolóban is működik. F5-tel nincs szükség semmi egyébre. Az **Attach Debugger** esetén a tárolót `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug` beállítással kellett elindítani, és ugyanazt az összeállítást kell futtatnia, amely a projekt kimeneti mappájában van. Ha nem, a **Hibakeresés** kimenetben egy „No Hot Reload:” kezdetű sor megadja az okot, és e nélkül végezhet hibakeresést.
- Közvetlenül egy projekt megnyitása után a hivatkozásai még töltődnek. Az OpenDevelop ilyenkor megkérheti, hogy kicsit később alkalmazza újra a módosítást.

A Hot Reloadot egy .NET 10-es konzolalkalmazással, az Apple `container` eszközében, Apple-chipes macOS-en teszteltük. A webprojekteket, a Dockert, a Podmant, a Windowst és a Linuxot nem teszteltük.

### Adatbázis-kezelő {#database-explorer-and-chat}

A panel egy **Kapcsolat hozzáadása...** lehetőséget és egy **Adatbázisok** csomópontot mutat. A fejlesztők Linuxon és macOS-en létrehoztak egy SQLite-kapcsolatot. Én egyet sem próbáltam ki.

A [Csevegés](chat.md) az OpenDevelop része, nem telepítendő kiegészítő.

### Code Quality {#code-quality}

Megnyitja a **Code Quality Analyzer** nézetet egy **Függőségi mátrix** lappal, a **Szerelvény hozzáadása** és **Az aktuális projekt szerelvényének hozzáadása** gombbal, valamint a „Please select an assembly” szöveggel. Szerelvény betöltését nem próbáltuk ki.

### Reguláris kifejezések eszköztára {#regular-expressions-toolkit}

Dokumentumfülként nyílik meg. Írjon be egy mintát a **Reguláris kifejezés** mezőbe és némi szöveget az alatta lévő mezőbe, majd válassza a **Keresés** gombot. A találatok az **Érték**, az **Index**, a **Vég**, a **Hossz** és a **Csoportok** adatukkal jelennek meg. Csak a **Keresés** gombot próbáltuk ki.

### AddIn Scout {#addin-scout}

A lap bal oldalt a kiegészítők és elérési útjaik listájával, jobb oldalt a részletekkel nyílik meg.

### Icon Editor {#addins-that-did-not-work}

Egy ikon képeit minden méretben és színmélységben mutatja. A fejlesztők Windowson próbálták ki, én pedig megnyitottam egy ikont a `v6.0.1`-gyel macOS-en.

### StyleCop-szabályok {#stylecop}

A Source Analysis kiegészítőt, amely StyleCoppal ellenőrizte a kódot, már nem adjuk ki. Ha megvan, távolítsa el a **Kiegészítőkezelőben**. Nincs rá szükség: [adja hozzá a `StyleCop.Analyzers` NuGet-csomagot](packages.md#add-a-package) a C#-projektjéhez. Összeállításkor a fordító a szabályokat figyelmeztetésként jelzi, például SA1300 számmal. A csomag 1.2.0-beta.556 verzióját egy kis konzolprojekttel, macOS-en, `dotnet build` paranccsal próbáltam ki, nem az IDE-ben.

## Kiegészítő eltávolítása {#remove-an-addin}

Jelölje ki a **Telepített** listában, válassza az **Eltávolítás** vagy a **Letiltás** parancsot, majd indítsa újra. Lásd: [Kiegészítők](addins.md).
