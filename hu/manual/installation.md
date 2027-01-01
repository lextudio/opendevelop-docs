---
description: Töltse le és telepítse az OpenDevelopot Windowson, macOS-en vagy Ubuntun, és válassza ki a szükséges .NET-futtatókörnyezetet és SDK-t.
---

# Az OpenDevelop telepítése

Ha telepítés nélkül szeretné kipróbálni az OpenDevelopot, nyissa meg a [webes verziót](web.md) Chrome-ban vagy Edge-ben. Ez előzetes verzió, és nem olyan stabil, mint a telepített.

## Mire van szükség {#what-you-need}

- Windowst, macOS-t vagy Ubuntut futtató számítógép. Lásd: [Támogatott rendszerek](#supported-systems). Az [Android-táblagépekre](../features/mobile-and-web.md#on-an-android-tablet) és az [iPadre](../features/mobile-and-web.md#on-the-ipad) készülő verziók hamarosan megjelennek.
- A [.NET 11-futtatókörnyezet](https://dotnet.microsoft.com/download/dotnet/11.0), amely magát az OpenDevelopot futtatja.
- Egy .NET SDK, amely összeállítja a projektjeit. Az SDK telepítője tartalmazza a hozzá tartozó futtatókörnyezetet, így a .NET 11 SDK mindkettőt lefedi. Az új projektek a .NET 10-et célozzák, ha annak futtatókörnyezete is telepítve van, egyébként a rendelkezésre álló legújabb verziót.
- Már meglévő projektek esetén: ezeknek [SDK-stílusúnak](projects.md#sdk-style) kell lenniük. A régebbi projektfájlok nem támogatottak.

## Támogatott rendszerek {#supported-systems}

| Rendszer | Processzor | Támogatás |
|---|---|---|
| Windows | x64, ARM64 | Hivatalos |
| macOS | Apple-chip | Hivatalos |
| Ubuntu 26.04 vagy újabb | x64, ARM64 | Hivatalos |
| Más Linux-disztribúciók | x64, ARM64 | Lehetőség szerinti |

A **Hivatalos** azt jelenti, hogy az OpenDevelopot összeállítjuk és teszteljük az adott rendszerre, és dolgozunk az ott előforduló hibákon.

A **Lehetőség szerinti** azt jelenti, hogy az OpenDevelop futhat ott, de nem teszteljük. A disztribúciónak glibc 2.43-as vagy újabb verzióra van szüksége. Jelenthet hibát, de nem ígérünk javítást. Ha a hiba Ubuntun is előfordul, írja meg a jelentésben.

Amit ez a kézikönyv a Linuxon futó IDE-ről mond, az Ubuntura vonatkozik.

## Letöltés és indítás {#download-and-start}

Töltse le a rendszeréhez való fájlt a [kiadások oldaláról](https://github.com/lextudio/OpenDevelop/releases), és olvassa el az ismert problémákat a kibocsátási megjegyzésekben.

**Windows.** Csomagolja ki az `OpenDevelop-win.7z` fájlt. A Windows 11 maga is megnyitja a `.7z` fájlokat; a régebbi verziókhoz a 7-Zip szükséges. Futtassa az `OpenDevelop.exe` fájlt, ARM64-es gépen pedig az `OpenDevelopARM64.exe` fájlt.

A kiadásokban a Windows 11-hez készült `OpenDevelop-setup.exe` is megtalálható. Letölti az OpenDevelopot, bekér egy mappát, és oda telepíti. A legújabb kiadást használja. A felhasználói profilban lévő mappához nincs szükség rendszergazdai jogosultságra. A telepítő nem telepíti a .NET-et: figyelmeztet, ha a futtatókörnyezet hiányzik. Ha az IDE nem indul el, lásd: [Az OpenDevelop indítása Windowson](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md).

**macOS.** Nyissa meg az `OpenDevelop-macos.dmg` fájlt, és másolja az OpenDevelopot az Alkalmazások mappába. Az első indításkor a macOS megkérdezi, hogy megnyitja-e az internetről letöltött programot: válassza a **Megnyitás** gombot. A 6.0.0-s verziótól az OpenDevelop alá van írva, és az Apple ellenőrizte.

Ha a macOS nem enged megnyitni egy régebbi verziót, távolítsa el a karanténjelölést, és indítsa el újra:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu és más Linux-disztribúciók.** Csomagolja ki az `OpenDevelop-linux-x64.tar.xz` vagy az `OpenDevelop-linux-arm64.tar.xz` fájlt, és futtassa a benne lévő `OpenDevelop` fájlt. Ha nem indul el, a szükséges kódtárakról lásd: [Az OpenDevelop indítása Linuxon](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md).

A 6.0.1-es verziótól az `OpenDevelop` indítószkript olyan .NET SDK-t is megtalál, amely nincs a `PATH` változóban, például a `~/.dotnet` mappában. Ha nem talál .NET 11 futtatókörnyezetet, megmondja, mit kell telepíteni.

A fájlokat és mappákat megnyitó vagy mentő párbeszédpanelek a `zenity` vagy a `kdialog` programot használják. Ha egyik sincs telepítve, nem jelenik meg ilyen párbeszédpanel. Ubuntun a `sudo apt install zenity` paranccsal telepítheti az egyiket.

## A .NET SDK kiválasztása {#choose-the-net-sdk}

Az OpenDevelop az **Eszközök > Beállítások > Általános > .NET SDK** lapon kiválasztott SDK-val fordítja, vizsgálja hibakereséssel és teszteli a projektjeit. Az alapértelmezett a teljes rendszerre telepített SDK.

A lap felsorolja az OpenDevelop által talált SDK-kat, legfeljebb a .NET SDK 11-ig. Ha másikat szeretne használni, például egy újabb SDK-t vagy egy mappába kicsomagolt SDK-t, válassza az **Egyéni útvonal hozzáadása...** gombot.

### Buildeszközök Windows rendszeren {#build-tools}

Windows rendszeren ugyanazon a lapon található a **Buildeszközök** csoport. Ez adja meg, melyik program buildeli a .NET-projekteket:

- **.NET-projektek buildelése a .NET CLI-vel** – ez az alapértelmezés.
- **.NET-projektek buildelése a Visual Studio MSBuild eszközével**. A visszaállítás, a buildelés, az újraépítés, a tisztítás és a közzététel ekkor ezzel a programmal fut, a fent kiválasztott SDK-val. A közzétételt ezzel a beállítással még nem próbáltuk ki.

Alatta választható ki a használandó Visual Studio vagy Build Tools: **Automatikus**, amely a legújabbat veszi, egy elem a listából vagy egy Ön által kijelölt mappa. A [C++-projekteknek](cpp-projects.md) és a rájuk hivatkozó projekteknek mindig szükségük van rá, bármit választott is fent. Ha a kiválasztott már nincs meg, üzenet jelenik meg. Az OpenDevelop nem használ helyette másikat. A módosítás azonnal érvényes, újraindítás nélkül.

MSBuild használatakor vegye figyelembe a következőket:

- Az F#-projekteknek szükségük van az F#-fordítóra, amelyet a Visual Studio Installerrel lehet hozzáadni. Enélkül használja a .NET CLI-t.
- Ha a Visual Studio túl régi a kiválasztott SDK-hoz, az OpenDevelop ugyanabból a mappából a legújabb olyan régebbi SDK-t veszi, amelyet ez a Visual Studio használni tud, és amely elég új a projektekhez. Ha nincs ilyen, vagy a `global.json` rögzíti az SDK-t, üzenet jelzi ezt. Ezt az esetet még nem próbáltuk ki.
- Az OpenAvalont használó projekthez az OpenDevelop 6.0.1-gyel érkező OpenAvalon-verzió vagy újabb kell. A régebbi verziók nem buildelhetők MSBuilddel.
- A második nyelvű erőforrásokat tartalmazó projekt `MSB3086` hibával leállhat. Lásd: [Hibaelhárítás](troubleshooting.md#al-exe).

## Frissítések {#updates}

A **Súgó > Frissítések keresése** parancs újabb kiadást keres. A frissítéshez töltse le az új verziót, és cserélje le vele a régit. A beállításai a felhasználói fiókja egyik mappájában tárolódnak, nem a programmappában.

::: tip Ha a 6.0.0 egyik kiadásra jelölt verzióját használja
A **Frissítések keresése** parancs az RC9-ben és az újabb verziókban felkínálja a legújabb verziót. Az RC8-ban és a régebbiekben azt jelzi, hogy a legújabb verziót használja: ilyenkor saját maga töltse le a legújabbat a [kiadások oldaláról](https://github.com/lextudio/OpenDevelop/releases).
:::

Ha az OpenDevelopot Windowson az `OpenDevelop-setup.exe` fájllal telepítette, a frissítéshez futtassa újra. Az OpenDevelopot a Windows **Gépház > Alkalmazások** lapján távolíthatja el.

## Az IDE nyelve {#language-of-the-ide}

A menük és az ablakok nyelvét az **Eszközök > Beállítások > Általános > Felhasználói felület nyelve** lapon választhatja ki. Az angolon kívül 21 nyelv közül választhat: kínai (egyszerűsített és hagyományos), cseh, holland, finn, francia, német, magyar, olasz, japán, koreai, norvég, lengyel, portugál (portugáliai és brazíliai), román, orosz, spanyol (spanyolországi és mexikói), svéd és török.

Az OpenDevelop 6.0.2-től a menüsor jobb végén, a **Bejelentkezés** vagy a GitHub-fiókja bal oldalán lévő nyelvgombot is használhatja. A nyelveket a saját nevükön sorolja fel, az aktuálisat pipa jelöli, és a választás azonnal érvényes. A gomb egérrel használható. Billentyűzettel a beállítási lapot használja.

Sok szöveg mesterséges intelligenciával készült fordítás, amelyet még egyetlen anyanyelvi beszélő sem olvasott el. Írja meg nekünk, mi a hibás, [a saját nyelve hibajegyében](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Következő lépés: [Az első projekt](first-project.md).
