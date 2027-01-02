# Az OpenDevelop felhasználói kézikönyve

Ez a kézikönyv azoknak szól, akik programok írására használják az OpenDevelopot. A 6.0.2-es verziót írja le Windowson, macOS-en és Ubuntun, vagyis a [támogatott rendszereken](installation.md#supported-systems). A többi Linux-disztribúciót lehetőség szerint támogatjuk.

## Kezdje itt {#start-here}

1. [Az OpenDevelop telepítése](installation.md): töltse le, indítsa el, és válasszon .NET SDK-t.
2. [Az első projekt](first-project.md): hozzon létre, állítson össze és futtasson egy konzolalkalmazást.
3. [Projektek és megoldások](projects.md): nyisson meg egy megoldást, adjon hozzá fájlokat és hivatkozásokat, és válassza ki az indítási projektet.

Az alábbi lapok aszerint vannak csoportosítva, hogy mire van szüksége: az oktatóanyagok gyakorlással tanítanak, a gyakorlati útmutatók egy-egy feladatban segítenek, a referencialapok pedig visszakereshető tényeket sorolnak fel.

## Oktatóanyagok {#tutorials}

- [Az első projekt](first-project.md): hozzon létre, állítson össze és futtasson egy konzolalkalmazást.
- [Több projekt egy megoldásban](several-projects.md): adjon hozzá egy osztálykódtárat, hivatkozzon rá, és futtassa a programot.
- [Útmutatók](walkthroughs.md): rövid leírások C#-hoz, asztali, webes és mobilprogramokhoz, hibakereséshez, Githez, csevegéshez és kiegészítőkhöz.

## Gyakorlati útmutatók {#everyday-work}

### Beállítás {#setting-up-the-ide}

- [Az OpenDevelop telepítése](installation.md): töltse le, indítsa el, és válasszon .NET SDK-t.
- [OpenDevelop böngészőben](web.md): használja az IDE-t Chrome-ban vagy Edge-ben telepítés nélkül (előzetes verzió), és tudja meg, hol vannak a fájljai.
- [A webes verzió elhelyezése saját kiszolgálón](web-server.md): tegye elérhetővé egy saját címen.
- [Betűtípusok, színek és témák](appearance.md): az IDE témája, a szerkesztő betűtípusa és a kód színei.
- [Ablakok, panelek és elrendezések](windows.md): panelek megjelenítése és elrejtése, elrendezések mentése és alkalmazása, valamint a tárolásuk helye.
- [Kiegészítők](addins.md): kiegészítők telepítése, frissítése és eltávolítása a Kiegészítőkezelővel.
- [Extra kiegészítők (előzetes verzió)](extra-addins.md): az opendevelop-addins tárház kiegészítői.
- [HTML IntelliSense](html-intellisense.md): a HTML-fájlok nyelvi kiszolgálójának telepítése.
- [Dockerfile-kiemelés és -kiegészítés](dockerfile.md): a Dockerfile-ok színezése és a nyelvi kiszolgálójuk telepítése.

### Kódírás {#write-code}

- [Projektek és megoldások](projects.md): nyisson meg egy megoldást, adjon hozzá fájlokat és hivatkozásokat, és válassza ki az indítási projektet.
- [Kód szerkesztése](editor.md): kódkiegészítés, navigáció, keresés, refaktorálás és formázás.
- [Könyvjelzők](bookmarks.md): sorok megjelölése és ugrás közöttük.
- [Csevegés és AI-kódkiegészítés](chat.md): munka egy Ön által telepített kódolóügynökkel.
- [.resx-fájlok fordítása](translator.md): fordítások szerkesztése és ellenőrzése.
- [Sok fájl fordítása együtt](translation-projects.md): egyetlen lista, azonos kifejezésekkel, az alkalmazás összes fájljához.
- [Keresés](search.md): szöveg keresése fájlokban és a Keresési eredmények panel értelmezése.
- [NuGet-csomagok](packages.md): egy projekt csomagjainak hozzáadása, eltávolítása és visszaállítása.
- [Szövegsablonok (T4)](text-templates.md): kódot vagy szöveget író `.tt` sablonok futtatása.
- [Vizuális tervezők](designers.md): az XAML-fájlok és az űrlapok tervezőnézete.
- [F#-projektek](fsharp.md): mi működik F#-ban, a fájlok sorrendje, a parancsfájlok, a tesztek és a hibakeresés.
- [Visual Basic és F# WPF-fel és Windows Formsszal](vb-fsharp-desktop.md): sablonok, a tervező és egy összeállítási korlát.
- [C++-projektek](cpp-projects.md): mit kell telepíteni Windowson, és mit jelentenek a hibaüzenetek.
- [Python](python.md): kiegészítés, futtatás, hibakeresés és tesztek Pythonhoz (előzetes kiegészítő).
- [PowerShell](powershell.md): parancsfájlok és Pester-tesztek írása, futtatása és hibakeresése (előzetes kiegészítő).
- [.NET MAUI-tervező](maui-designer.md): MAUI-oldalak tervezése macOS-en, Windowson és Linuxon (előzetes kiegészítő).

### Összeállítás, futtatás és tesztelés {#build-run-and-test}

- [Összeállítás](building.md): összeállítási parancsok, konfigurációk, hibák és csomagok.
- [Hibák és tennivalók](problems.md): a Hibalista és a Feladatlista panel.
- [Hibakeresés](debugging.md): töréspontok, lépésenkénti végrehajtás, változók és indítási profilok.
- [Egységtesztelés](unit-testing.md): tesztek keresése, futtatása és hibakeresése az Egységtesztek panelen.
- [Webes projektek](web-projects.md): ASP.NET Core-projektek létrehozása és futtatása: Web API, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK és emulátorok](android.md): az Android SDK-kezelő és az Eszközkezelő.
- [Android-alkalmazások](android-apps.md): Android-alkalmazás összeállítása és futtatása az emulátorban, parancssorból és hibakereséssel.
- [iOS-alkalmazások](ios-apps.md): iOS-alkalmazás összeállítása és futtatása a szimulátorban, parancssorból és hibakereséssel.
- [Program közzététele](publishing.md): lemezkép, csomag, Android-alkalmazás vagy webkiszolgálóra szánt mappa készítése.
- [Szerelvény olvasása a forráskódja nélkül](assemblies.md): .dll vagy .exe megnyitása C#-fájlokból álló, írásvédett projektként.
- [Az OpenDevelop használata az ILSpy helyett](ilspy.md): keresés, elemzés, metaadatok, IL, összehasonlítás és PDB-fájlok.

### További eszközök {#other-tools}

- [Git](git.md): a módosított fájlok és sorok megtekintése, commit készítése, összehasonlítás és az előzmények olvasása.
- [GitHub](github.md): bejelentkezés, valamint tárház klónozása és megnyitása.
- [A terminál](terminal.md): parancssor az IDE-n belül.
- [C# és F# Interactive](interactive.md): kód futtatása beírás közben, projekt nélkül.
- [Google Cloud](google-cloud.md): Cloud Run-szolgáltatások és -naplók megtekintése, valamint üzembe helyezés a Cloud Runban a `gcloud` segítségével (előzetes kiegészítő).
- [AWS Lambda](aws-lambda.md): Lambda-függvények és -naplók megtekintése, valamint üzembe helyezés a Lambdában a `dotnet lambda` segítségével (előzetes kiegészítő).
- [Azure Functions](azure-functions.md): Azure Functions-projektek létrehozása és helyi futtatása a Core Tools segítségével (előzetes kiegészítő).

### Problémák megoldása {#fix-problems}

- [Hibaelhárítás](troubleshooting.md): mi a teendő, ha az összeállítás, a tervező, a tesztek vagy a szerkesztő nem működik.

## Referencia {#reference}

- [Projekttípusok és nyelvek](templates.md): az Új projekt ablak, és hogy melyik sablon melyik feladathoz való.
- [Billentyűparancsok](shortcuts.md): a menük billentyűparancsai egy helyen.
- [A Beállítások ablak](options.md): mire valók az Eszközök > Beállítások egyes lapjai, hivatkozásokkal az azokat ismertető lapokra.
- [A Kezdőlap és a Súgó menü](start-page.md): legutóbbi megoldások újbóli megnyitása, a Web hivatkozásai és a Névjegy ablak.

## Magyarázatok {#explanation}

- [A .NET-futtatókörnyezet és a .NET SDK](dotnet-sdks.md): melyik .NET futtatja az IDE-t, és melyik állítja össze a projektjeit.
- [Miért kérdezi meg az OpenDevelop, hogy megbízik-e egy mappában](workspace-trust.md): mit akadályoz meg a Korlátozott mód, és miért.
- [Hogyan kapja a kód a színeit](coloring.md): a nyelvtan, a nyelvi szolgáltatás és a hozzájuk tartozó beállítások.

## Lap írása {#write-a-page}

Ha egy lap hiányzik vagy hibás, lásd: [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Segítségkérés {#getting-help}

Kérdéseket, ötleteket és hibajelentéseket egyaránt szívesen fogadunk [GitHub-hibajegyként](https://github.com/lextudio/OpenDevelop/issues). Írja meg, melyik verziót használja (ezt a **Súgó > Névjegy** paranccsal nézheti meg), és milyen operációs rendszert.

## Jelölések {#conventions}

Az **Összeállítás > Megoldás összeállítása** jelentése: nyissa meg az **Összeállítás** menüt, és válassza a **Megoldás összeállítása** parancsot. Az **Eszközök > Beállítások** parancs a beállítások ablakát nyitja meg; az utána álló nevek az ablakban lévő kategóriát és lapot jelölik.

A billentyűparancsok a Windowsra és a Linuxra vonatkoznak. macOS-en a Command billentyű használható a Ctrl helyett, így a Ctrl+S egyben Command+S is. A macOS néhány billentyűparancsot magának tart fenn, ezért ott néhány parancsnak más a billentyűje: a **Futtatás hibakereső nélkül** billentyűje az Alt+F5. Bármelyik billentyűparancsot módosíthatja az **Eszközök > Beállítások > Általános > Billentyűzet** lapon.

A 6.0.1-es verziótól a billentyűk a Visual Studio billentyűi, hacsak nem választ másik [billentyűsémát](shortcuts.md).
