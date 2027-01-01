# Hibaelhárítás

Keresse meg a tünetet, majd kövesse a hivatkozást. Minden bejegyzés olyan jelenséget ír le, amely a mai OpenDevelopban előfordul.

## Az összeállítás nem indul el, vagy azonnal meghiúsul {#the-build-does-not-start-or-it-fails-at-once}

- **A megoldás Korlátozott módban van.** Az OpenDevelop által nem megbízhatónak tekintett megoldás olvasható és szerkeszthető, de nem állítható össze, nem futtatható és nem tesztelhető, és hibakeresés sem végezhető benne. Válassza az **Eszközök > Munkaterület-megbízhatóság** parancsot, hogy megbízhatónak jelölje a mappáját. Lásd: [Az első projekt](first-project.md#open-a-project-you-already-have).
- **A projekthez újabb .NET szükséges.** Az összeállítás az **Eszközök > Beállítások > Általános > .NET SDK** lapon kiválasztott SDK-t használja. Ha a projekt olyan .NET-verziót céloz, amelyet ez az SDK nem támogat, válasszon másik SDK-t, vagy mappában lévő SDK esetén válassza az **Egyéni útvonal hozzáadása** gombot. Lásd: [Az OpenDevelop telepítése](installation.md#choose-the-net-sdk) és [Összeállítás](building.md).
- **A projektfájl régi típusú.** Az OpenDevelop csak az SDK-stílusú projekteket támogatja. Lásd: [hogyan ismerhető fel és alakítható át egy régi projekt](projects.md#sdk-style).

## A build MSB3086 és al.exe hibával leáll {#al-exe}

Windows rendszeren a [Visual Studio MSBuild eszközével](installation.md#build-tools) a második nyelvű erőforrásokat (például `Strings.de.resx`) tartalmazó projekt `MSB3086: Task could not find al.exe` hibával leállhat. Az `al.exe` eszköz a .NET Framework SDK eszközei közé tartozik. Az OpenDevelopon kívül futtatott MSBuild esetén is ez történik. Tegye az alábbiak egyikét:

- Telepítse a .NET Framework SDK eszközeit a Visual Studio Installerrel.
- Adja hozzá a következőt a projektfájlhoz. A .NET SDK ekkor maga írja meg ezeket a fájlokat, `al.exe` nélkül:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## Az első összeállítás sokáig tart {#the-first-build-takes-a-long-time}

Egy projekt első összeállítása letölti a NuGet-csomagjait, ami néhány percig tarthat. Az OpenAvalont használó projekt azt is letölti. A későbbi összeállítások gyorsak. Lásd: [Összeállítás](building.md#packages).

## A szerkesztő olyan hibákat jelöl, amelyek az összeállításkor nem jelentkeznek {#the-editor-marks-errors-that-the-build-does-not-have}

Az első összeállítás előtt a szerkesztő megjelölhet olyan típusokat és más neveket, amelyeket még nem talál. Az összeállítás letölti a csomagokat, és létrehozza a hiányzó kódot, ezután a jelölések eltűnnek. Állítsa össze a megoldást. Lásd: [Az első OpenAvalon-program](../ui-framework/first-program.md).

## A tervezőnézet üres, vagy azt jelzi, hogy nem tud rajzolni {#the-design-view-is-empty-or-says-it-cannot-draw}

- **A még soha össze nem állított programnak nincs mit megjelenítenie.** Először állítsa össze a megoldást. Lásd: [Vizuális tervezők](designers.md).
- **macOS-en és Linuxon a Microsoft WPF-et használó program nem rajzolható meg.** Ezt a tervezőnézet jelzi. Állítsa át a projektet az OpenAvalonra. Lásd: [WPF- vagy Windows Forms-program áttelepítése](../ui-framework/migrating.md).
- **A projekt újabb OpenAvalont használ, mint az IDE.** A tervezőnézet ekkor az OpenDevelop frissítését kéri. A program összeállítása és futtatása továbbra is működik. Lásd: [Frissítések](installation.md#updates).
- **Egy Windows-űrlap a vezérlői helyett dobozokat mutat.** Lassú számítógépen az IDE indítása után elsőként megnyitott űrlap drótváz maradhat az OpenAvalont használó projektekben. A tervező magától megrajzolja az űrlapot, amint elkészült a képe. Ez nem érinti a kódját.

## Egy üzenetablak a képernyőn marad Linuxon {#message-box-stays}

X11 használatakor egy párbeszédpanel fölötti üzenetablak a(z) **OK** választása után is látható maradhat, amíg a következő ablak meg nem nyílik. Ekkor már nincs funkciója, és semmi sem vész el. Ez az OpenDevelop 6.0.1 ismert korlátja.

## Az ablakok villognak vagy feketék maradnak Linuxon Waylanddel {#wayland}

A 6.0.1-es verziótól az ablakok Waylanden új módon jelennek meg; ezt csak GNOME alatt, Mesa-illesztőprogramokkal teszteltük. Ha az ablakok villognak, feketék maradnak vagy nem frissülnek tovább, indítsa el az OpenDevelopot így, és [írja meg nekünk](https://github.com/lextudio/OpenDevelop/issues), milyen illesztőprogramot és asztali környezetet használ:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Wayland alatt a Hot Reload jelvény **Élő vizuális fa** gombja nem hozza előtérbe az OpenDevelopot. Váltson az ablakára saját maga.

## Egy menü vagy billentyű furcsán viselkedik GNOME alatt {#gnome}

- A megnyitott menü az asztalra kattintás után is nyitva marad. A bezárásához nyomja le az Escape billentyűt.
- A GNOME maga használja a Ctrl+Alt+F10 billentyűkombinációt. A **Futtatás kényszerítése a kurzorig** parancshoz válasszon másik billentyűt az **Eszközök > Beállítások > Általános > Billentyűzet** helyen.

## Az Egységtesztek panel nem mutat teszteket, vagy nem tudja futtatni őket {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

A panel csak a Microsoft.Testing.Platformon keresztül futtat teszteket. A .NET 10 xUnit-, MSTest- vagy NUnit-sablonjából készült projekt a régebbi VSTest-futtatót használja. Lásd: [A Microsoft.Testing.Platform használata](unit-testing.md#microsoft-testing-platform).

## A program soha nem áll meg egy töréspontnál {#a-breakpoint-is-never-hit}

Állítsa össze a Debug konfigurációt, és állítsa össze újra, ha a kód a legutóbbi összeállítás óta megváltozott. Lásd: [Hibakeresés](debugging.md#if-a-breakpoint-is-not-hit).

## Egy fájlban nincsenek javaslatok vagy színek {#no-suggestions-or-no-colors-in-a-file}

Az IDE a fájl nyelvét a kiterjesztéséből ismeri fel. Először ezt ellenőrizze. A Korlátozott módban lévő megoldásban csak alapvető színezés van. Lásd: [Betűtípusok, színek és témák](appearance.md) és [HTML IntelliSense](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Ha továbbra sem megy {#still-stuck}

Nyisson hibajegyet a [GitHubon](https://github.com/lextudio/OpenDevelop/issues). Írja meg, melyik verziót használja (ezt a **Súgó > Névjegy** paranccsal nézheti meg), milyen operációs rendszert, és mit tett. Kérdéseket és ötleteket is szívesen fogadunk ott.
