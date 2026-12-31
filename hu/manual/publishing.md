# Program közzététele

Amikor a programja készen áll mások számára, az OpenDevelop elkészítheti, amit ők telepítenek: macOS-re lemezképet, Windowsra vagy Linuxra csomagot, Android-alkalmazást vagy egy mappát webkiszolgálóra.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [OpenAvalon-alkalmazás közzététele](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Mit készíthet {#formats}

| Eredmény | Mire | Hol készül |
|---|---|---|
| Lemezkép (`.dmg`) vagy alkalmazás (`.app`, `.zip` formában is) | macOS | macOS |
| Csomag (`.msix`) | Windows és a Microsoft Store | Windows |
| Csomag (`.deb`) | Debian és Ubuntu | Linux vagy macOS |
| Bundle (`.aab`) vagy közvetlen telepítésre szolgáló fájl (`.apk`) | Android és Google Play | Bármely rendszer |
| Mappa webkiszolgálóra | Böngészők | Bármely rendszer |

A parancs az OpenAvalont használó programoknál, az asztali Uno Platform-programoknál, valamint az Android- és böngészőprojekteknél érhető el. A Windowsra és Linuxra készülő csomagokhoz `OpenAvalon.Sdk` 12.0.0-preview.236 vagy újabb szükséges.

A többi ablakos program csak a macOS-formátumokat kapja, és csak akkor, ha egyszerű keretrendszert céloz, például `net10.0`. A Microsoft WPF-hez vagy Windows Formshoz készült projektnél, például `net10.0-windows` céllal, nincs meg a parancs: használja a `dotnet publish` parancsot a [Terminálban](terminal.md). Az ASP.NET Core-projektnek van [**Közzététel mappába**](web-projects.md#publish) parancsa.

## Közzététel {#publish}

1. A **Projektek** panelen kattintson a jobb gombbal a projektre, és válassza a **Közzététel** parancsot.
2. **Mi készüljön:** válassza ki az eredményt. Ami a számítógépén nem készíthető el, az szürke, az indoklással együtt.
3. **Az alkalmazás adatai:** adja meg a nevet, az alkalmazásazonosítót, például `com.example.notes`, és a verziót. `.deb` esetén a **Karbantartó** adatait is adja meg `Name <name@example.com>` formában. Mindenki elolvashatja, aki megkapja a csomagot. Ezek az értékek a projektfájlba kerülnek.
4. **Beállítások:** válassza ki a processzort és [az aláírást](#signing). Ezek az Ön választásai, a projektet nem módosítják.
5. Válassza ki **az eredmény mappáját**, és indítsa el. A mappában lévő régebbi eredmény megmarad.
6. Az utolsó lap felsorolja a lépéseket, mindegyiket pipával és az időtartamával. Ha kész, a **Megjelenítés mappában** megnyitja a mappát.

Ha meghiúsul, a **Kimenet** panel megmutatja, miért.

Az utolsó lap a parancsot is mutatja: egyetlen `dotnet publish` tulajdonságokkal. Másolja ki, ha ugyanezt parancsfájlban vagy CI-ben szeretné elvégezni. Jelszavak nincsenek benne.

macOS-en a **Testreszabás** fájlokat hoz létre a projektben, például `Platforms/macOS/Info.plist`, amelyekbe további információkat vehet fel. Ettől kezdve ezeket használja.

## Szüksége van aláírásra? {#signing}

Az aláírás megmondja a rendszernek, ki készítette a programot. Első tesztként saját aláírás nélkül is boldogul:

| Mire | Saját aláírás nélkül | Aláírással |
|---|---|---|
| macOS | A macOS eleinte blokkolja a letöltést. A felhasználók a **Rendszerbeállítások > Adatvédelem és biztonság** alatt engedélyezik | Rendesen megnyílik, miután az Apple ellenőrizte |
| Windows | A Microsoft Store átveszi a csomagot, és maga írja alá. A Store-on kívül a Windows nem telepíti | A Windows ott telepíti, ahol a tanúsítvány megbízható |
| Linux | A `.deb` nincs aláírva | |
| Android | Tesztkulcs, csak próbákhoz | A Google Play elfogadja |

A kulcsok és tanúsítványok Önhöz tartoznak, nem a projekthez. Az **Eszközök > Beállítások > Eszközök** alatt találhatók, fajtánként egy lapon. A jelszavakat a rendszer titkos adatok tárolójában tartja. Az ilyen tárolóval nem rendelkező Linux-számítógép minden alkalommal kéri a jelszót.

### macOS {#macos}

Az Apple Developer Program fizetős tagsága és egy App Store Connect-kulcs szükséges. Válassza az **Aláírás** melletti **Csapat hozzáadása** gombot, és kövesse a lépéseket. A kulcshoz **Admin** hozzáférés kell, az Apple pedig csak egyszer kínálja fel a fájlját, ezért tartsa biztonságos helyen. Az OpenDevelop a Mac kulcskarikáján tárolja. Ez nem az az Xcode-os bejelentkezés, amelyet az [iOS-alkalmazások](ios-apps.md#sign-the-app) használnak.

Ha a Macjén még nincs **Developer ID Application** tanúsítvány, az OpenDevelop végigvezeti az igénylésen. Ezután aláírja a programot, ellenőrzésre elküldi az Apple-nek, és a választ az eredményhez csatolja.

Az utolsó lap lépései: aláírás, a lemezkép elkészítése, elküldés az Apple-nek, várakozás az Apple ellenőrzésére és a válasz csatolása. Aláírás közben számolja a fájlokat, például „60 / 87”. Az Apple ellenőrzése általában néhány percig tart, néha tovább.

- Ha a macOS a kulcskarika jelszavát kéri, válassza a **Mindig engedélyez** lehetőséget. Különben minden fájlnál újra kéri.
- A macOS nem tud olyan alkalmazást aláírni, amelyben a program mellett, a `Contents/MacOS` mappában olyan mappa van, amelynek a nevében pont szerepel. Az OpenDevelop ezt az elején jelzi. Az ilyen mappák a `Contents/Resources` mappába valók.

Már összeállított alkalmazáshoz használja az **Eszközök > Mac-alkalmazás aláírása** parancsot. Ez egy másolaton dolgozik, magát az alkalmazást nem módosítja.

### Windows {#windows}

A **Windows-aláírás** lap a kódaláíró tanúsítványait sorolja fel. Ha a kulcs egy aláíró tokenen van, a token egy ablaka kérheti a PIN-kódját.

A **Teszttanúsítvány létrehozása** egy évig érvényes tanúsítványt készít. Az OpenDevelop fájlban tárolja, nem a Windows tanúsítványtárában. A Windows az ezzel aláírt csomagot csak olyan számítógépen telepíti, ahol a tanúsítvány megbízható: válassza a **Tanúsítvány mentése** parancsot, vigye oda a fájlt, és saját maga tegye megbízhatóvá. Ezt az OpenDevelop nem végzi el.

A Microsoft Store-hoz válassza az **Aláírás nélkül, a Microsoft Store-hoz** lehetőséget, és adja meg a Partner Centerben látható **Közzétevő** értéket.

### Android {#android}

Az **Android-aláírás** lap a kulcsait tartalmazza. Az **Android-kulcs hozzáadása** újat készít, vagy fájlból vesz egyet.

::: warning Őrizzen másolatot a kulcsról
Egy alkalmazás minden frissítéséhez ugyanaz a kulcs kell, mint korábban. Ha elveszíti a kulcsot vagy a jelszavát, lehet, hogy nem tudja frissíteni az alkalmazást. Használja a **Másolat mentése** parancsot.
:::

Egy kulcs eltávolítása a listából nem törli a fájlját.

## Mit próbáltunk ki {#what-was-tried}

A fejlesztők a 6.0.0 kiadása előtt a következőket próbálták ki:

| Eredmény | Mit próbáltak ki |
|---|---|
| `.msix` | A varázslóval készült Windows x64-en, aláírás nélkül. A benne lévő program elindul; a csomagot nem telepítették |
| `.deb` | A varázslóval készült Ubuntu 26.04-en, ARM64-en, és a tartalmát ellenőrizték. A program elindul. Az `apt` paranccsal való telepítést nem próbálták ki |
| `.app` és `.zip` | macOS-en készült ugyanazzal a paranccsal, tanúsítvány nélkül. A programot nem indították el |
| `.apk` | Az OpenDevelop által készített kulccsal írták alá, és a Google `apksigner` eszközével ellenőrizték. Nem telepítették |
| `.dmg`, `.aab`, mappa webkiszolgálóra | Nem próbálták ki |
| Az Android- és Windows-kulcsok lapjai | Android-kulcs hozzáadása, mentése és eltávolítása Windowson és Ubuntun |

A valódi Apple-tanúsítvánnyal való aláírást egyszer próbálták ki a **Mac-alkalmazás aláírása** ablakban. A tanúsítvány működött, de a macOS elutasította az alkalmazást, mert a program mellett olyan mappa volt, amelynek nevében pont szerepelt. Az Apple ellenőrzését sem ebből az ablakból, sem a **Közzététel** parancsból nem próbálták ki.
