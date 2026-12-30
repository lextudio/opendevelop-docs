---
title: 'OpenDevelop böngészőben, Android-táblagépen és iPaden'
description: Próbálja ki az ingyenes OpenDevelop IDE-t Chrome-ban vagy Edge-ben, telepítés nélkül. Az Android-táblagépekre és az iPadre készülő verziók hamarosan megjelennek. Mit tudnak az egyes verziók, és mi marad ki belőlük.
---

# Böngészőben, Android-táblagépen és iPaden {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

Az OpenDevelop **weblapon** is fut: az [ide.opendevelop.net](https://ide.opendevelop.net/) címen a következő verzió előzetese érhető el. Az **Android-táblagépekre** és az **iPadre** készülő verziók hamarosan megjelennek. Mindegyik a valódi IDE, nem pedig kisebb másolat: a munkaterület, a szerkesztő és a C#-szolgáltatás ugyanaz, mint az asztali verzióban, a megjelenítést pedig az [OpenAvalon](/openavalon/) végzi.

::: info Az Android- és az iPad-verzió még nem érhető el
Ma még nem tölthetők le, és a megjelenésüknek még nincs időpontja. Ez a lap azt írja le, amit a fejlesztői buildek tudnak. Az első kiadásig ez változhat.
:::

## Áttekintés {#at-a-glance}

| | Asztali gép | Böngésző | Android-táblagép | iPad |
|---|---|---|---|---|
| Állapot | Megjelent: [telepítés](../manual/installation.md) | Előzetes verzió: [megnyitás](https://ide.opendevelop.net/) | Hamarosan | Hamarosan |
| Követelmény | Windows, Apple-chipes macOS vagy Ubuntu, .NET 11-gyel | Chrome vagy Edge számítógépen | ARM64-es táblagép Android 11 vagy újabb rendszerrel | iPadOS 17 vagy újabb |
| C#-kód szerkesztése kódkiegészítéssel és hibajelzésekkel | Igen, Visual Basic is | Igen, Visual Basic is | Igen | Igen |
| Összeállítás és NuGet-csomagok visszaállítása | Igen | Igen | Igen | Igen |
| WPF-tervező | Igen | Igen | Igen | Nem |
| Windows Forms-tervező | Igen | Igen | Nem | Nem |
| Konzolos, WPF- és Windows Forms-programok futtatása és hibakeresése | Igen | Igen | Igen | Igen |
| ASP.NET Core-programok futtatása és hibakeresése | [Igen](../../manual/web-projects.md) | Nem | Igen | Igen |
| Hot Reload | [Igen](../manual/debugging.md#change-code-while-it-runs) | Nem | Nem | Nem |
| Egységtesztek | [Igen](../../manual/unit-testing.md) | Nem | xUnit.net v3 és MSTest | Nem |
| Program közzététele | [Igen](../../manual/publishing.md) | Nem | Nincs kipróbálva | Nincs kipróbálva |
| Git | Igen, a számítógépén lévő Gittel és bármilyen kiszolgálóval | Igen, maga a Git, GitHub-tárházakkal | Igen, maga a Git | Igen, az alkalmazás részét képező Gittel |
| Csevegés kódolóügynökökkel | [Igen](../../manual/chat.md) | Nem | Nem | Nem |
| Terminál | Igen, a rendszer parancsértelmezőjével | Igen, néhány paranccsal | Igen, az Android parancsértelmezőjével | Igen, néhány paranccsal |

## Böngészőben {#in-the-browser}

Nyissa meg az [ide.opendevelop.net](https://ide.opendevelop.net/) címet, és már használhatja is az IDE-t. Semmit sem kell telepítenie, még a .NET-et sem: a lap tartalmaz egy .NET SDK-t.

- **Bármikor kipróbálhat egy ötletet** egy új projektben: ez lehet konzolos program, WPF-ablak, Windows Forms-űrlap vagy kódtár, C#, Visual Basic vagy F# nyelven. [Sem bejelentkezés, sem előkészület](../../manual/web.md#make-a-project) nem szükséges hozzá.
- **Számítógép beállítása nélkül tanulhat C#-ul.** A kezdők Visual Studio, Visual Studio Code és .NET SDK nélkül is [megírhatják, futtathatják és hibakereséssel vizsgálhatják az első programjukat](../../manual/web.md#learn-csharp).
- **Nyílt forráskódú,** mint az egész OpenDevelop, az MIT-licenc alatt. Bárki letöltheti [a kódot](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), módosíthatja, és futtathat belőle saját példányt.
- **A lapon működik, nem kiszolgálón.** Az IDE, a fordítók és az Ön programja WebAssembly-kód a Chrome vagy az Edge védőfalában. A kiszolgáló fájlokat küld, és ha használja a Gitet, továbbítja annak kéréseit a GitHubnak. [Semmit sem tárol](../../manual/web.md#open-source). A NuGet-csomagok közvetlenül a nuget.org webhelyről érkeznek.
- **A programon végzett teljes munkához készült:** létrehozáshoz, szerkesztéshez, tervezéshez, összeállításhoz, futtatáshoz és hibakereséshez.
- **A címe alapján nyithat meg egy GitHub-tárházat:** a `https://ide.opendevelop.net/open/<owner>/<repository>` cím klónozza a tárházat, és megnyitja a megoldását. A módosításait a Gittel commitolhatja és pusholhatja. A Githez [be kell jelentkezni a GitHubon](../../manual/web.md#github-sign-in); minden más működik bejelentkezés nélkül is.
- **Konzolos programokat állíthat össze, futtathat és vizsgálhat hibakereséssel** C#, Visual Basic és F# nyelven. Működnek a feltételes töréspontok, a lépésenkénti végrehajtás, a hívási verem, a változók és a kivételek.
- **Megnyithatja a számítógépe egyik mappáját.** A módosítások mindkét irányban átkerülnek. Az ilyen mappán kívül tárolt fájlok a böngészőben maradnak, a lap bezárása után is, amíg nem törli a webhely adatait.
- **WPF-ablakokat és Windows Forms-űrlapokat tervezhet** az [OpenAvalont](/openavalon/) használó projektekben, a programot pedig külön lapon vagy külön ablakban futtathatja és vizsgálhatja hibakereséssel.

Ami kimarad belőle: a csevegés, a Hot Reload, a `dotnet publish` és az ASP.NET Core-programok futtatása. Az F#-fájlok színezve jelennek meg, de kódkiegészítés nélkül. A Firefox és a Safari nem támogatott. Az első látogatás nagy letöltéssel jár, és az SDK akkor töltődik le, amikor megnyit egy projektet; a böngésző mindkettőt megőrzi a következő látogatásig.

A kézikönyv [OpenDevelop böngészőben](../../manual/web.md) című lapja leírja, hogyan kezdjen hozzá, milyen projekteket tud futtatni, és hol vannak a fájljai. Ha Ön szeretné eldönteni, mikor változzon a webes verzió, [helyezze el a saját kiszolgálóján](../../manual/web-server.md).

## Android-táblagépen {#on-an-android-tablet}

- **C#-projekteket szerkeszthet és állíthat össze** magán a táblagépen, NuGet-csomagokkal. Az összeállításhoz nincs szükség sem számítógépre, sem kiszolgálóra.
- **WPF-ablakokat tervezhet** érintéssel: húzzon be egy vezérlőt az eszközkészletből, helyezze át, és módosítsa a tulajdonságait.
- **Futtathat és hibakereséssel vizsgálhat** konzolos, WPF-, Windows Forms- és ASP.NET Core-programokat, valamint xUnit.net v3- és MSTest-egységteszteket. Az ablakos programok futás közben eltakarják az IDE-t.
- **Magát a Gitet használhatja** az IDE-ben és a terminálban.
- **Használhatja a terminált**, amelyhez egy billentyűsor is tartozik olyan billentyűkkel, amelyek a képernyő-billentyűzetről hiányoznak, például Esc, Tab és Ctrl.

Kimarad belőle a Windows Forms-tervező, az F#-projektek, a Hot Reload, a csevegés, valamint a C# és az F# Interactive.

Ez a rész a táblagépen futó IDE-ről szól. Ha az asztali IDE-vel szeretne **Androidra** készülő alkalmazásokat írni, lásd: [Android- és iOS-alkalmazások](../../features/mobile.md).

## iPaden {#on-the-ipad}

- **Szerkeszthet, összeállíthat és futtathat** konzolos, WPF-, Windows Forms- és ASP.NET Core-programokat magán az iPaden. A NuGet-csomagok működnek, és az összeállításhoz nincs szükség sem számítógépre, sem kiszolgálóra.
- **Hibakereséssel vizsgálhatja őket** töréspontokkal, lépésenkénti végrehajtással, a hívási veremmel és a változókkal. Az ablakos programok külön ablakban nyílnak meg az IDE mellett.
- **Használhatja a Gitet** az IDE-ben és a terminálban. A Git az alkalmazás része.
- **Megnyithatja a Fájlok alkalmazás mappáit**, és ott módosíthatja a fájlokat.
- **XAML-kódot szerkeszthet** kódkiegészítéssel.

Az iPaden mindennek egyetlen alkalmazásban kell futnia. Ezért nincsenek tervezők, F#-projektek és egységtesztek, nincs Hot Reload és csevegés, és nem telepíthetők kiegészítők.

## Mit próbáltunk ki {#what-was-tried}

Az Androidra készült fejlesztői buildek emulátoron futottak, valódi táblagépen még nem, az iPadre készültek pedig egyetlen, iPadOS 17 rendszerű iPaden. Ezek a fejlesztők eredményei; ehhez a laphoz nem használtam a két verziót. A webes verzió nyilvános webhelyét Apple-chipes Macen próbáltam ki, Chromium-alapú böngészőben: konzolos és WPF-programokat állítottam össze, futtattam és vizsgáltam hibakereséssel C# nyelven, valamint egy űrlapot terveztem C# és egyet Visual Basic nyelven.
