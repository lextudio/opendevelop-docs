---
description: Használja az ingyenes OpenDevelop IDE-t Chrome-ban vagy Edge-ben telepítés nélkül. Mi működik, mi nem, hol tartja a böngésző a fájljait, és hogyan ne veszítse el őket.
---

# OpenDevelop a böngészőben

A webes verzió az IDE egy weboldalon: [ide.opendevelop.net](https://ide.opendevelop.net/). Semmit sem kell telepíteni, még a .NET-et sem. A szerkesztő, a fordító és a programjai a böngészőben, a saját számítógépén futnak. Amikor csak ki szeretne próbálni egy ötletet, [hozzon létre új projektet](#make-a-project). [A GitHub egy tárházát is megnyithatja](#open-a-repository) a címe alapján.

::: warning Ez előzetes verzió
Fejlesztői összeállítás. Lehet újabb a legutóbbi kiadásnál, és nem olyan stabil, mint az asztali verzió. A fontos projekteket tartsa [a számítógépe egy mappájában](#where-your-files-are), vagy pusholja őket a GitHubra. Napi munkához [telepítse az OpenDevelopot](installation.md).
:::

## Mikor használja az asztali verziót {#desktop-version}

A webes verzió jó arra, hogy bármikor új projektben kipróbáljon egy ötletet, belenézzen egy tárházba, és kis programokhoz. [Telepítse az asztali verziót](installation.md), ha a következőket szeretné:

- ASP.NET Core-programok vagy egységtesztek futtatása
- a kód módosítása a program futása közben Hot Reloaddal
- program közzététele
- munka kódoló ügynökökkel a **Csevegés** panelen, vagy kiegészítők telepítése
- GitHubtól eltérő Git-kiszolgáló használata

[Ez a táblázat](../features/mobile-and-web.md#at-a-glance) összehasonlítja az összes verziót, a részletek pedig [az alábbi listában](#what-does-not-work) találhatók.

## Nyílt forráskódú, rejtett kiszolgáló nélkül {#open-source}

- **A kódot bárki megszerezheti.** Az OpenDevelop MIT-licencű nyílt forráskódú szoftver, a webes verzió is: itt van [a forrása](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), itt pedig [az elkészült webhely](https://github.com/lextudio/opendevelop-web). Elolvashatja, összeállíthatja, módosíthatja, és [elhelyezheti saját kiszolgálón](web-server.md). A webhely tárházának előzményei megnevezik azt az OpenDevelop-commitot, amelyből az egyes frissítések készültek.
- **Egy program teljes munkafolyamata egyetlen lapon.** Hozzon létre vagy klónozzon projektet, szerkessze, tervezze meg az ablakait, állítsa össze, futtassa és végezzen hibakeresést, majd pusholja a módosításait. [Az alábbi táblázat](#project-types) megmondja, melyik projektnél mi működik.
- **Minden a böngésző homokozójában fut.** Az IDE, a fordítók és a programjai WebAssembly formában futnak Chrome-ban vagy Edge-ben. Nincs nálunk fiók.
- **A kiszolgáló két dolgot csinál.** Elküldi a webhely fájljait. És amikor Gitet használ a GitHubbal, továbbítja a Git kéréseit, mert a GitHub nem válaszol más webhelyek lapjainak. Amit klónoz vagy pushol, az ekkor áthalad rajta, de nincs olyan kódja, amely tárolná. Az [adatvédelmi oldal](../privacy.md#opendevelop-in-the-browser) elmondja, mit naplózhat a Cloudflare. [A programját](https://github.com/lextudio/opendevelop-web/blob/master/server.js) is elolvashatja.

Nem kell a szavunkat adottnak vennie. Nyissa meg a böngésző fejlesztői eszközeit, és nézze meg a **Network** lapot. A webhelyen kívül az IDE a nuget.org-ot és az Ön által hozzáadott csomagforrásokat éri el, amikor csomagokat keres vagy állít vissza. A Git kérései a webhelyre mennek, a `/github/` kezdetű címekre. Egy Ön által futtatott program maga is elérhet más kiszolgálókat. Lásd az [adatvédelmi oldalt](../privacy.md#opendevelop-in-the-browser).

## Amire szüksége van {#what-you-need}

- Aktuális Chrome vagy Edge számítógépen, bekapcsolt grafikus gyorsítással. A Firefox, a Safari és a telefonok nem működnek.
- Legalább 1440 × 900-as képernyő. A tervezőkhöz jobb az 1920 × 1080. Ezek a rendszer méretezése utáni méretek: egy 200%-os 2880 × 1800-as képernyő 1440 × 900-nak számít. A lap nem indul el olyan képernyőn, amelynek a rövidebb oldala 500 alatt van.
- Jó kapcsolat az első látogatáshoz: körülbelül 90 MB, mielőtt az ablak megjelenik, és körülbelül további 130 MB, amikor megnyitja az első projektet, a .NET SDK, az összeállítás és a C#-szolgáltatás miatt. Ezeket a számokat a webhely fájljaiból számoltuk. A böngésző megtartja a fájlokat, így a későbbi látogatások gyorsabban indulnak.

Kisebb képernyőn csináljon helyet a tervezőnek: kapcsolja be az [automatikus elrejtést](windows.md) az olyan paneleknél, mint a **Kimenet** és a **Git-módosítások**, vagy zárja be őket.

Ha a böngésző vagy a képernyő nem tudja futtatni az OpenDevelopot, a lap még a nagy letöltés előtt megmondja, mi hiányzik, és hivatkozik az asztali verzióra.

## Ötlet kipróbálása új projektben {#make-a-project}

Ha ki szeretne próbálni valamit, hozzon létre új projektet. Nem kell hozzá bejelentkezés, telepítés és a számítógépén lévő mappa sem. Válassza ki a megfelelő sablont:

| Mit szeretne kipróbálni | Sablon |
|---|---|
| Kódrészletet, algoritmust vagy NuGet-csomagot | **Console App** |
| Ablakot XAML-lel | **OpenAvalon WPF Application** |
| Vezérlőket tartalmazó űrlapot | **OpenAvalon Windows Forms App** |
| Több program által megosztott kódot | **Osztálykönyvtár** |

Mindegyik megvan C#, Visual Basic és F# nyelven. [Ez a táblázat](#project-types) megmondja, melyiknél mi működik.

Konzolprogramnál ezek a lépések. Eltérnek [az asztali verzió lépéseitől](first-project.md).

1. Válassza a **Fájl > Új > Megoldás** parancsot, jelölje ki a **Console App** sablont, és válassza a **Tovább** gombot. Ha a lista rövid, csak a korábban használt sablonokat tartalmazza: válassza a **Minden projekttípus** elemet.
2. Írja be a `HelloWorld` nevet. Tartsa meg a `/home/OpenDevelop Projects` helyet, amely a böngészőben van, vagy adjon meg a számítógépe egy mappáját a `/folders` alatt: lásd [alább](#open-a-folder-of-your-computer).
3. Hagyja bejelölve a **Könyvtár létrehozása a megoldásnak** beállítást, és válassza a **Létrehozás** gombot. Közvetlenül a `/home` vagy `/folders` mappában lévő projekt nem állítható össze.
4. Az első projektnél a lap letölti a .NET SDK-t, és a **Loading the .NET SDK…** (A .NET SDK betöltése) üzenetet mutatja. Várjon, amíg a projekt megjelenik a **Projektek** panelen. Ekkor megnyílik a fő forrásfájlja.
5. Nyomja le a Ctrl+F5 billentyűkombinációt. A program összeállításra kerül, és a **Terminál** panelen fut, mivel nincs konzolablak.
6. Nyomja le az F5 billentyűt a hibakereséshez. A hibakereső a böngészőhöz készült, és [kevesebbet tud](#what-does-not-work), mint az asztali verzióé.

A Chrome és az Edge néhány billentyűparancsot magának tart fenn, például a Ctrl+N, Ctrl+T és Ctrl+W kombinációt. Ezekhez a parancsokhoz használja a menüket.

A WPF- vagy Windows Forms-projekt ugyanígy indul. Az ablaka vagy űrlapja megnyílik a tervezőben, kivéve az F#-os űrlapot, és [a program saját fülön fut](#run-a-wpf-program).

Csomag kipróbálásához válassza a **Projekt > Csomagok kezelése** parancsot. A projekt megtartásához [másolja a lemezére vagy pusholja](#where-your-files-are).

### Ha C#-ot tanul {#learn-csharp}

Megírhatja és futtathatja az első programját anélkül, hogy számítógépet állítana be hozzá. Nem kell Visual Studio, Visual Studio Code, .NET SDK és fiók: nyissa meg a lapot, hozzon létre egy **Console App** projektet, és nyomja le a Ctrl+F5 billentyűkombinációt. A kódkiegészítés, a hibajelölések és a töréspontos hibakereső kezdettől rendelkezésre áll. Ez olyan számítógépen is segít, ahol nem telepíthet programokat, ha van rajta Chrome vagy Edge.

A Visual Studio Code-nak is van webes verziója, de olvasásra és szerkesztésre készült. A [dokumentációja](https://code.visualstudio.com/docs/setup/vscode-web) szerint ott nem érhető el a terminál és a hibakereső, a kód futtatásához pedig az asztali alkalmazást, a GitHub Codespacest vagy egy másik számítógéphez vezető alagutat ajánl. Az OpenDevelop magán a lapon állítja össze, futtatja és debuggolja a programját, mögötte számítógép nélkül.

Mielőtt belekezd, tudja ezt: az első látogatás [nagy letöltés](#what-you-need), a programjai pedig csak ebben a böngészőben vannak meg, amíg [máshová nem menti őket](#where-your-files-are).

## Minta kipróbálása {#try-a-sample}

1. Válassza a **Fájl > Megnyitás > Projekt/megoldás** parancsot. Az ablak a `samples` mappában indul.
2. Nyissa meg a `Menu` mappát, és jelölje ki a `Menu.csproj` fájlt. Az OpenDevelop megkérdezi, megbízik-e a mappában; válassza a **Megbízás a mappában** gombot.
3. Nyomja le a Ctrl+F5 billentyűkombinációt. A program összeállításra kerül, és a **Terminál** panelen fut, ahol megkérdezi a nevét.
4. A hibakereséshez állítson be töréspontot a `Program.cs` fájlban, és nyomja le az F5 billentyűt. Lásd: [Hibakeresés](debugging.md).

A további minták: `FSharp`, `VisualBasic` és `Mouse`.

## A GitHub egy tárházának megnyitása {#open-a-repository}

### Az IDE-ből {#from-the-ide}

1. Válassza a **Fájl > GitHub-tárház megnyitása** parancsot vagy a Kezdőlapon lévő gombot.
2. [Jelentkezzen be](#github-sign-in). Az ablak ezután felsorolja a tárházait.
3. Jelöljön ki egyet, vagy írja be az `owner/name` értéket vagy a github.com-os címét a **Tárház** mezőbe. Választhat másik ágat is.
4. Válassza a **Klónozás** gombot. Az OpenDevelop az almoduljaival együtt klónozza a tárházat, és megnyitja.

### Cím alapján {#by-an-address}

Írja a tárház tulajdonosát és nevét a `https://ide.opendevelop.net/open/` után:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Nyissa meg ezt a címet Chrome-ban vagy Edge-ben. Amíg az IDE betöltődik, a lap kéri, hogy jelentkezzen be a GitHubra. Válassza a **Sign in** gombot, és a megnyíló ablakban engedélyezze az **OpenDevelop Web** alkalmazást. Lásd: [Bejelentkezés a GitHubra](#github-sign-in).
2. A tárház az almoduljaival együtt klónozásra kerül, és a lap mutatja a folyamat állását. A **Cancel** leállítja.
3. Az OpenDevelop megkérdezi, megbízik-e a mappában. Ezután megnyitja a megoldást. Ha nincs, egy projektet vagy a README-t nyitja meg.

A klón a böngészőben, a `/home/repos/<owner>/<repository>` mappában van. Ha ugyanazt a címet újra megnyitja, az OpenDevelop azt a klónt nyitja meg a módosításaival együtt, és nem tölti le újra. Az új commitokhoz használja a `git pull` parancsot.

### Hivatkozás a saját tárházára {#link-to-your-repository}

Egy ilyen címmel a README-ben mások telepítés nélkül megnyithatják a projektjét. Másolja ki ezt a sort, és írja be a tárháza tulajdonosát és nevét:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- A látogatóknak számítógépen futó Chrome vagy Edge szükséges, és be kell jelentkezniük a GitHubra, nyilvános tárháznál is. Írja ezt a hivatkozás mellé.
- Először maga nyissa meg a hivatkozást, és állítsa össze ott a projektet. [Nem minden projekt működik](#project-types).

## A Git használata {#git}

A [Git-módosítások és a Git Workbench](git.md) ugyanúgy működik, mint az asztali verzióban: előkészíthet, commitolhat, fájlokat hasonlíthat össze, és megnézheti ott az előzményeket. `git` parancsokat a **Terminál** panelen is beírhat. Ez [maga a Git](https://github.com/lextudio/web-git), 2.98-as verzió, a lapon. Az első commit előtt mondja meg a Gitnek, ki Ön, és használja azt a nevet és címet, amelyet a commitokon szeretne látni:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Ezután a tárház mappájában:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Az ágak, a `merge`, `rebase`, `stash`, `tag`, `submodule` és a `--depth` kapcsolós klónozás is működik. Ami másik programot igényel, az nem: hookok, SSH, Git LFS, lapozó és szerkesztő. Ezért a commit üzenetét `-m` kapcsolóval adja meg.

Ha Ön is, más is commitolt, a `git pull` megkérdezi, hogyan egyesítse őket. Használja a `git pull --rebase` vagy a `git pull --no-rebase` parancsot.

Ha új projektben szeretné használni a Gitet, írja be a mappájában a `git init` parancsot. Az új projekteknek nincs `.gitignore` fájljuk, ezért az első `git add .` előtt hozzon létre egyet a `bin/`, `obj/` és `.od/` sorokkal.

- Csak a github.com tárházai működnek, HTTPS-en keresztül. A GitHub SSH-címét HTTPS-címként használja.
- [A számítógépe egy mappájában](#open-a-folder-of-your-computer) nincs Git, mert a `.git` mappája kimarad a lapból. Ott a számítógépe Gitjét használja.
- A teljes tárháznak el kell férnie a böngésző memóriájában, és egy push legfeljebb körülbelül 100 MB lehet.
- Egy megnyíló tárház ettől még lehet, hogy nem állítható össze. Egy Uno Platform-projektnél a csomagok visszaállítása kifutott a memóriából.

### Bejelentkezés a GitHubra {#github-sign-in}

Mindenhez, ami a GitHubra megy, be kell jelentkezni: klónozáshoz (nyilvános tárházéhoz is), `git pull` és `git push` parancshoz. A lap akkor kéri, amikor szükséges, és a GitHub saját oldalán jelentkezik be. Maga is bejelentkezhet: válassza a **Sign In** lehetőséget a menüsor jobb végén. Egy táblázat mutatja, mi működik bejelentkezés nélkül és bejelentkezve. Ezután ott a képe és a neve, egy menüvel a hozzáférés kezeléséhez és a kijelentkezéshez.

Az **OpenDevelop Web** egy GitHub-alkalmazás, a webhely nem tart nyilván fiókot és jelszót. A bejelentkezés csak a lap memóriájában van. Véget ér, amikor bezárja vagy újratölti a lapot, és legfeljebb nyolc óra elteltével.

| Teendő | Ami szükséges hozzá |
|---|---|
| Nyilvános tárház klónozása | A bejelentkezés |
| Privát tárház klónozása | A bejelentkezés és az alkalmazás telepítése az adott tárházhoz |
| Push | A bejelentkezés, az alkalmazás telepítése az adott tárházhoz és írási jog |

Ha az alkalmazás nincs telepítve egy tárházhoz, válassza a neve alatti menüben a **Tárházak hozzáférésének kezelése** parancsot. A `git` hibaüzenete is tartalmazza a címet. A GitHubon kiválaszthatja, mely tárházakat használhatja az alkalmazás. Más tárházának módosításához először forkolja a GitHubon, és a saját forkját nyissa meg.

Új projektekhez, a számítógépe mappáihoz, commitokhoz, illetve szerkesztéshez, összeállításhoz, futtatáshoz és hibakereséshez nem kell bejelentkezni.

A fejlesztők a **Sign In** és a **GitHub-tárház megnyitása** funkciót egy, a GitHubot helyettesítő programmal tesztelték, magával a GitHubbal még nem.

## Mely projektek működnek {#project-types}

A **Fájl > Új > Megoldás** a táblázat minden típusát kínálja az utolsó kettő kivételével. Az új konzolprogram vagy kódtár .NET 11-hez készül, az új WPF-program pedig .NET 10-hez, hacsak nem választ másik **Framework** értéket. Mindkettő fut.

| Projekt | Szerkesztés | Összeállítás | Tervezés | Futtatás | Hibakeresés |
|---|---|---|---|---|---|
| **Console App** C#, Visual Basic vagy F# nyelven | Igen | Igen | | Igen, a **Terminál** panelen | Igen |
| **Osztálykönyvtár** C#, Visual Basic vagy F# nyelven | Igen | Igen | | Egy azt használó programból | Egy azt használó konzolprogramból |
| **OpenAvalon WPF Application** C# vagy Visual Basic nyelven | Igen | Igen | Igen | Igen, [saját fülön](#run-a-wpf-program) | [Igen](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** F# nyelven | Igen | Igen | Nincs kipróbálva | Igen, [saját fülön](#run-a-wpf-program) | [Igen](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** C# vagy Visual Basic nyelven | Igen | Igen | [Igen](#design-a-form) | Igen, [saját fülön](#run-a-wpf-program) | [Igen](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** F# nyelven | Igen | Igen | Nem, az űrlapot kódban írja meg | Igen, [saját fülön](#run-a-wpf-program) | [Igen](#debug-a-wpf-program) |
| Tesztprojektek (xUnit, NUnit, MSTest) | Igen | Igen | | Nem | Nem |
| ASP.NET Core és Node.js | Szövegként | Nem | | Nem | Nem |

Az utolsó két típus meglévő projektjeit megnyithatja, de futtatásukhoz az [asztali verziót](installation.md) használja.

## Windows Forms-űrlap tervezése {#design-a-form}

Az új Windows Forms-projekt az űrlapját a [tervezőben](designers.md#windows-forms-programs) nyitja meg, alatta a forráskóddal. Húzzon vezérlőket az **Eszközkészlet** panelről az űrlapra, módosítsa őket a **Tulajdonságok** panelen, és kattintson duplán egy gombra a kattintáskezelőjének megírásához.

- **Az új projektet egyszer állítsa össze.** Addig az űrlap alatti sor azt írhatja, hogy a `System.ComponentModel.Container` típus nem található. Az összeállítás eltünteti.
- A saját projektje vezérlői is az összeállítás után jelennek meg az űrlapon.

## WPF- vagy Windows Forms-program futtatása {#run-a-wpf-program}

Nyomja le a Ctrl+F5 billentyűkombinációt, vagy válassza a **Hibakeresés > Futtatás hibakereső nélkül** parancsot. A program a böngésző új fülén nyílik meg.

- Ha nem nyílik meg fül, a böngésző letiltotta. Kattintson a program nevét tartalmazó **Show** hivatkozásra, amely ekkor megjelenik az IDE lapján.
- A program összes ablaka ezen az egy fülön van. A program akkor ér véget, amikor bezárja az utolsó ablakát vagy a fület.
- A program által módosított fájlok visszakerülnek az IDE-be, ha így ér véget. Ha az IDE-ből állítja le, ezek a módosítások elvesznek.
- A háttérben lévő fül megáll, ezért az a program, amelyet nem debuggol, vár, amíg Ön az IDE-t nézi.
- Az ablakokat az OpenAvalon lapon lévő saját verziója rajzolja, nem az, amelyet a projektje megnevez.
- Windows Formsnál a fül a képernyő: minden űrlapnak van benne címsora, és ott mozgathatja, átméretezheti, teljes méretre és kis méretre állíthatja az űrlapot, de nem viheti ki belőle. A fogd és vidd a programon belül működik, más ablakokból vagy ablakokba nem.

### WPF- vagy Windows Forms-program hibakeresése {#debug-a-wpf-program}

Nyomja le az F5 billentyűt. A program saját böngészőablakban nyílik meg, így az IDE mellé teheti. A töréspontok, a helyi változók és a lépések ugyanúgy működnek, mint konzolprogramban, és a program ablaka nem fogad bevitelt, amíg a program szünetel. A Shift+F5 befejezi a programot, és bezárja az ablakát.

A **Hibakeresés > Megszakítás** az ilyen programot csak akkor állítja meg, ha történik valami az ablakában, például rákattint egy gombra.

F#-os WPF-projektben az XAML hibája csak az összeállítás kimenetében látható. A **Hibalista** panel csak azt írja, hogy az összeállítás meghiúsult.

## A számítógépe egy mappájának megnyitása {#open-a-folder-of-your-computer}

1. Válassza a **Fájl > Megnyitás > Projekt/megoldás** parancsot, majd az **Open a folder of this computer...** lehetőséget. A mappát a lapra is húzhatja.
2. A böngésző megkérdezi, hogy a lap láthatja és módosíthatja-e a fájlokat. Engedélyezze.
3. A mappa ezután a `/folders` alatt van, a saját nevén. Ott nyissa meg a projektjét.

Amit ment, a lemezére kerül, amit pedig más programok ott módosítanak, a lapra. Ha egy fájl mindkét oldalon módosult, az OpenDevelop megkérdezi, melyiket tartsa meg. Ha tíznél több fájlt töröl, a lemezen való törlés előtt rákérdez.

- A `bin`, `obj`, `.git` és `node_modules` mappák nem cserélődnek. Ezért az ilyen mappában [nincs Git](#git).
- Egy mappa legfeljebb 20 000 fájlt és 1 GB-ot tartalmazhat. A 100 MB-nál nagyobb fájlok kimaradnak.
- A következő látogatáskor a böngésző újra engedélyt kérhet.

## Hol vannak a fájljai {#where-your-files-are}

| Fájlok | Hol | Mikor vesznek el |
|---|---|---|
| A számítógépe általa megnyitott mappája | A lemezén | Mint bármely más programnál |
| Minden más: új projektek, tárházklónok, csomagok, beállítások | Ebben a böngészőben, ezen a számítógépen, ennél a címnél | Ha törli a böngésző `ide.opendevelop.net` adatait, vagy bezárja a privát ablakot |

**A webhely adatainak törlése törli a projektjeit és klónjait, minden nem pusholt commitjával együtt.** Nálunk semmit sem tárolunk kiszolgálón, ezért senki sem tudja visszahozni őket, és más böngésző vagy számítógép nem mutatja őket. Időben pusholja a commitjait a `git push` paranccsal, vagy másolja a projektet a lemezére. Ha egy projektet a böngészőből a lemezére szeretne átvinni, nyissa meg a számítógépe egy mappáját, és másolja a projektet a **Terminál** panelen, például a `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects` paranccsal.

Egy fület használjon. A második azt írja, hogy az OpenDevelop egy másik fülön van megnyitva, és nem tartja meg a módosításait.

## Ami működik {#what-works}

- C# és Visual Basic szerkesztése kódkiegészítéssel és hibajelölésekkel. Az F# csak színezést kap.
- C#, Visual Basic és F# konzolprogramok összeállítása, futtatása és hibakeresése feltételes töréspontokkal, lépkedéssel, hívási veremmel, változókkal és kivételekkel.
- [OpenAvalont](../ui-framework/use-openavalon.md) használó projektek WPF-ablakainak tervezése, valamint [e programok futtatása és hibakeresése](#run-a-wpf-program) C#, Visual Basic és F# nyelven. A tervezőt F#-projektekkel nem próbáltuk ki.
- [Windows Forms-űrlapok tervezése](#design-a-form) C# és Visual Basic nyelven, valamint [a programok futtatása és hibakeresése](#run-a-wpf-program) C#, Visual Basic és F# nyelven, OpenAvalont használó projektekben.
- [A GitHub egy tárházának klónozása](#open-a-repository) és [a Git használata](#git) az IDE-ben és a **Terminál** panelen.
- NuGet-csomagok visszaállítása a nuget.org-ról. Másik csomagforrás csak akkor működik, ha engedi, hogy weboldalak olvassák (CORS).
- Szerelvények vizsgálata a [visszafejtővel](assemblies.md). A kód megszerzéséhez kattintson a jobb gombbal a szerelvény **Forráskód** mappájára, és válassza a **Forráskód letöltése (.zip)** parancsot. A fájlban az összes C#-fájl benne van, de projektfájl és erőforrások nincsenek, ezért ebben a formában nem állítható össze.
- A **Terminál** panel használata néhány paranccsal, köztük a `dotnet build` és a `dotnet run` paranccsal. A többi megtekintéséhez írja be a `help` parancsot.

## Ami az asztali verzióban megvan, de ebben nincs {#what-does-not-work}

- **A programja:** az ASP.NET Core-programok nem futnak. A program nem indíthat másikat, és nem nyithat hálózati socketeket. Nincs `dotnet publish`: program közzétételéhez az asztali verziót használja. A projekt nélküli C#-fájlok nem futnak.
- **Hibakereső:** nincs Hot Reload, csatlakozás folyamathoz, memóriakép, **Set Next Statement**, lambda a figyelőkifejezésekben, és nem lehet belépni a szimbólumok nélküli kódba, például magába a .NET-be.
- **Tesztek:** az **Egységtesztek** panel nem futtatja őket.
- **Git:** az egyetlen kiszolgáló a [GitHub](#git), és nincsenek hookok, SSH és Git LFS.
- **Eszközök:** nincs Csevegés, C# és F# Interactive, Android- és iOS-eszközök, sem más nyelvek nyelvi kiszolgálói. Kiegészítők nem telepíthetők.
- **SDK:** a lapnak egy .NET 11 SDK-ja van. Másikat nem választhat.

## A rendszerre támaszkodó projektfájlok {#msbuild}

A projektnek lehetnek operációs rendszerre vonatkozó feltételei és más programokat indító lépései. A webes verzióban az MSBuild ezt látja:

| Kifejezés | Érték |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, `'Linux'` vagy `'OSX'` esetén is | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

A könyvtárelválasztó a `/`. Itt ne hagyatkozzon a `$(NETCoreSdkRuntimeIdentifier)` értékre: nem mond semmit a böngészőről, és változhat.

Ezért az olyan feltétel, mint a `'$(OS)' != 'Windows_NT'`, igaz, de nincs parancsértelmező és rendszerparancs. Az `Exec` feladat vagy más, programot (például Git vagy npm) indító feladat az MSB6003 hibával meghiúsul, amely szerint az `sh` nem futtatható. `ContinueOnError="true"` esetén ez figyelmeztetés, és az összeállítás folytatódik.

Ha egy ilyen lépést csak a webes verzióban szeretne kihagyni, kérdezzen rá a böngészőre:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

Asztali gépen a lépés a korábbiak szerint fut. A fenti értékeket, ezt a feltételt és a hibát 2026. december 26-án ellenőriztem a nyilvános webhelyen a .NET SDK 11.0.101 verzióval, a feltételt macOS-en is, ahol a lépés lefut.

## Csak megbízható kódot futtasson {#only-run-code-that-you-trust}

Egy program csak a megnyitott megoldás fájljait kapja meg. De ugyanazon a címen fut, mint az IDE, és a benne lévő, a böngésző saját funkcióit használó kód elolvashatja és módosíthatja mindazt, amit a böngésző ahhoz a címhez tárol: a többi ottani projektjét és a beállításokat. Ezért mielőtt futtatná, nézze meg a mástól származó projektet, ahogyan asztali gépen is tenné. Lásd: [Miért kérdezi meg az OpenDevelop, megbízik-e egy mappában](workspace-trust.md).

## Ha leáll {#if-it-stops}

- Ha az OpenDevelop hiba miatt leáll, a lap magától újraindul. Ha ez három percen belül kétszer megtörténik, a **Start again** és a **Start with nothing open** lehetőséget kínálja fel.
- A mentett fájlok megmaradnak. A nem mentett szöveg is visszatér, a fül bezárása után is. A vissza nem hozható szöveg egy `/home/unsaved-` mappában van, amelynek a nevében ott az időpont.
- Ha a webhelynek új verziója van, a lap jelzi. A **Load it now** megtartja a fájljait.

## Saját kiszolgáló használata {#use-your-own-server}

[Elhelyezheti a webes verziót saját kiszolgálón](web-server.md), például ha maga szeretné eldönteni, mikor változzon.

## Licencek és adatvédelem {#licenses-and-privacy}

Lásd mindannak a [licenceit](https://ide.opendevelop.net/licenses/), amit a lap küld. A Gitnek saját licence van, a GPL 2, és [a forrása is nyilvános](https://github.com/lextudio/web-git). Lásd még az [adatvédelmi oldalt](../privacy.md#opendevelop-in-the-browser).

## Mit próbáltunk ki {#what-was-tried}

2026. december 23-án egy fejlesztői összeállítást próbáltam ki Chrome-ban macOS-en: a mintát, az összeállítást, a futtatást és a töréspontokat a három nyelven, a számítógép egy mappáját, a visszafejtőt, egy csomagfrissítést, a mentett fájlokat újratöltés után és a második fület. 2026. december 26-án a nyilvános webhelyet próbáltam ki macOS-en, egy másik program részét képező Chromium-alapú böngészőben: a C#-mintát törésponttal és lépkedéssel, egy új konzolprojektet, parancsokat a **Terminál** panelen és egy új C# WPF-projektet. Módosítottam az ablakát az XAML-ben, láttam a változást a tervezőben, futtattam a programot, és hibakeresést végeztem rajta egy gomb kattintáskezelőjében lévő törésponttal. A fájlok újratöltés után is megvoltak. Az a böngésző nem tud számítógépes mappákat megnyitni, és a program fülét sem nyitotta meg magától, ezért ezt a kettőt nem próbáltam ki a nyilvános webhelyen.

A fejlesztők egy C# WPF-programot is futtattak és debuggoltak a nyilvános webhelyen, Ardiában, egy másik Chromium-alapú böngészőben. F#-ban az elkészült webhelyen futtattak és debuggoltak ilyen programot a közzététel előtt. Visual Basic nyelven nem debuggoltak WPF-programot. A lap többi része a webes verzió forráskódjából és fejlesztőitől származik, akiknek az automatikus tesztjei a WPF-tervezőt és a WPF-programok futtatását is lefedik. Az Edge-et, a Windowst és a Linuxot nem próbáltuk ki. 2026. december 27-én a következő verziót próbáltam ki a nyilvános webhelyen ugyanabban a böngészőben: egy cím alapján megnyitott nyilvános tárházat, a `git status`, `git log` és `git pull` parancsot (ekkor még nem kellett hozzá bejelentkezés), a `dotnet build` és `dotnet run` parancsot, valamint egy új C# Windows Forms-projektet, amely összeállt, és megjelenítette az űrlapját. Aznap később bekapcsolták a GitHub-bejelentkezést, és láttam, hogy a lap kéri. Nem jelentkeztem be.

Aznap este a Windows Forms-tervezős és a magát a Gitet tartalmazó verziót próbáltam ki a nyilvános webhelyen: egy új C# és egy új Visual Basic Windows Forms-projektet, az **Eszközkészlet** panelről ráhúzott gombbal, Visual Basicben a kattintáskezelőjével. Egy böngészőben lévő új tárházban commitokat, egy címkét, a `git stash` és `git rebase` parancsot próbáltam ki a **Terminál** panelen, egy commitot a **Git-módosítások** panelen és a **Git Workbench** nézetet. Nem próbáltam ki a `git push` parancsot, az almodulokat, a képeket űrlapon, a projekt vezérlőit űrlapon, a Windows Forms-program hibakeresését, a visszafejtett kód letöltését és a teljes bejelentkezést: ezek a részek a forráskódot és a fejlesztők tesztjeit követik. A bejelentkezést és a push műveletet csak szimulált GitHubbal próbálták ki.

A képernyőméretek a fejlesztők 2026. december 28-i tesztjéből származnak: új WPF-projekt, az összes panel nyitva, a nyilvános webhelyen, Ardiában. A Windows Forms-tervezőt és egy önálló C#-fájlt különböző méretekben nem teszteltek.
