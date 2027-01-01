# Projekttípusok és nyelvek

A **Fájl > Új > Megoldás** megnyitja az Új projekt ablakot. A sablonjai az **Eszközök > Beállítások > Általános > .NET SDK** lapon kiválasztott .NET SDK-ból származnak, így a lista az, amelyet a `dotnet new list` mutat ehhez az SDK-hoz. A `dotnet new install` paranccsal hozzáadott sablonok is megjelennek.

Az ablaknak két lépése van: először sablont választ, majd elnevezi és beállítja a projektet. Ez a lap az OpenDevelop 6.0 ablakát írja le macOS-en. A régebbi verziókban egyetlen lap volt.

## 1. lépés: sablon választása {#step-1-choose-a-template}

![Az Új projekt ablak első lépése, a keresés a Console App sablonra szűkítve](../../manual/images/new-project.png)

Minden sablon az ikonjával, leírásával és egy sorral szerepel, amely a nyelveit és címkéit adja, például `C# · F# · VB · Common · Console`. A lista alatti sor megmondja, hány sablon látható.

- **Keresőmező.** Írja be egy név, rövid név, leírás vagy címke egy részét, például `console` vagy `blazor`. A mező a Ctrl+E billentyűparancsot mutatja, amelyet nem próbáltam ki. A `console` beírásakor a sor ezt mutatta: „1 of 238 template(s) match.” Ha az IDE más nyelven fut, az SDK sablonjainak neve azon a nyelven szerepel, ha az SDK-ban megvannak. A mező ekkor nem találja meg az angol nevet, de a rövid nevet, például `console`, `classlib`, `xunit` vagy `webapi`, továbbra is.
- **Bal oldal.** A **Projekttípus** egy csoportra szűkíti a listát: **Konzol**, **Asztali**, **Web**, **Mobil**, **Kódtár**, **Teszt**, **Felhő és szolgáltatások**, **AI** vagy **Egyéb**. A **Platform** a **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Böngésző** vagy **Tizen** sablonjaira szűkíti. A **Minden projekttípus** mindent mutat; az ehhez a laphoz használt összeállításon ez 55 bejegyzés volt. Miután létrehozott egy projektet, a tetején egy **Legutóbbiak** bejegyzés sorolja fel a használt sablonokat. Az ablak a legutóbb választott csoportot is megjegyzi.
- **Nyelvmező.** A keresőmező melletti mező nyelv szerint szűr. Alapértéke **Minden nyelv**. Nem tudtam ellenőrizni, milyen lehetőségeket kínál, mert a teszteszköz nem tudja olvasni a megnyitott listáját.

Jelöljön ki egy sablont, és válassza a **Tovább** gombot.

## 2. lépés: a projekt beállítása {#step-2-set-up-the-project}

![Az Új projekt ablak második lépése a Console App sablonhoz](../../manual/images/new-project-configure.png)

A cím megnevezi a sablont és a nyelvét, például „Configure your new project: Console App (C#)”.

1. Adja meg a **Projekt nevét**, és ellenőrizze a **Helyet**, különösen első alkalommal. A **Megoldás neve** a projekt nevét követi, hacsak meg nem változtatja. Az alsó sor, a **Létrehozás itt**, a létrehozandó mappát mutatja.
2. Hagyja bejelölve a **Könyvtár létrehozása a megoldásnak** beállítást, hogy a megoldásfájl saját mappába kerüljön.
3. A **Nyelv** a sablon nyelvét mutatja a .NET verziójával, például `C# (.NET 10)`.
4. Szükség esetén állítsa be a **Sablonbeállításokat**. Ezek magának a sablonnak a beállításai. A Console App például a következőket kínálja: **Framework**, **Target framework override**, **Nyelvi verzió**, **Skip restore**, **Do not use top-level statements** és **Enable native AOT publish**. A **További sablonbeállítások (speciális)** mező minden más beállítást úgy fogad el, ahogyan a `dotnet new` után beírná.
5. Válassza a **Létrehozás** gombot. Üres projektnév esetén a gomb le van tiltva. A **Vissza** gomb az első lépéshez tér vissza.

Amikor a **Létrehozás** gombot választottam, az OpenDevelop megírta a `HelloWorld.slnx` fájlt és a projektmappát. Mielőtt megnyitotta a megoldást, megkérdezte, megbízom-e a mappában; lásd: [Az első projekt](first-project.md#open-a-project-you-already-have).

## Nem .NET-projektek {#folder-projects}

A 6.0.1-es verziótól az Új projekt olyan projektet is létrehozhat, amelyet megoldás nem tartalmazhat, például Lazarus-projektet. Magában az OpenDevelopban nincs ilyen sablon; egy bővítményből származik, vagy Ön adta hozzá a `dotnet new install` paranccsal.

Ilyen sablonnál az OpenDevelop nem ír megoldást, és elrejti a megoldás mezőit. Az új projekt mappaként nyílik meg, mint a [Mappa megnyitása](projects.md#open-a-folder) esetén. Hagyja bejelölve a **Könyvtár létrehozása a projektnek** jelölőnégyzetet, hogy a projekt a saját nevét viselő mappába kerüljön; enélkül a fájlok közvetlenül a helyre kerülnek. Ezek a sablonok nem jelennek meg, ha megnyitott megoldáshoz ad hozzá projektet.

Ha ilyen sablont ír, adja meg a `template.json` fájljában a `"opens": "folder"` címkét.

## Melyik sablon melyik feladatra {#which-template-for-which-job}

| Amit szeretne | Keresse |
|---|---|
| Parancssori program | **Console App** |
| Kódmegosztásra szolgáló kódtár | **Osztálykönyvtár** |
| Windowsos asztali alkalmazás | **WPF-alkalmazás** vagy **Windows Forms App**; lásd: [Felhasználóifelület-keretrendszerek](../ui-framework/README.md) |
| WPF-alkalmazás Windowsra, macOS-re és Linuxra | **WPF Application (OpenAvalon)**. macOS-en kipróbáltuk: összeállítható, F5-tel elindul, és megnyílik a tervezőben |
| Weboldal vagy szolgáltatás | **ASP.NET Core** sablonok, **Blazor Web App**, **Web API**, **Worker Service** |
| Tesztek | **xUnit**, **MSTest** vagy **NUnit** tesztprojektek; lásd: [Egységtesztelés](unit-testing.md) |
| Telefonos vagy platformfüggetlen alkalmazás | **.NET MAUI**, **Avalonia**, **Uno Platform** |

A 6.0.1-es verziótól macOS-en és Linuxon a Microsoft WPF- és Windows Forms-sablonjai a lista végén állnak, **Csak Windows** jelölést kapnak, és megnevezik azt az OpenAvalon-sablont, amely mindenhol fut. Ha ott ilyen projektet hoz létre, az OpenDevelop megkérdezi, hozzáadja-e az `EnableWindowsTargeting` beállítást, amelyre a projektnek a Windowson kívüli összeállításhoz szüksége van. A **Mégse** visszatér az ablakhoz.

A WPF és a Windows Forms tervezőit a [Vizuális tervezők](designers.md) lap írja le.
