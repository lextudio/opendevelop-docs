# OpenAvalon

Az [OpenAvalon](/hu/openavalon/) a WPF és a Windows Forms nyílt forráskódú disztribúciója, amelyet a LeXtudio tart karban. Egy ismerős programozási modellt visz asztali, mobil- és böngészős célokra. Az OpenDevelop az OpenAvalont használja, más alkalmazások pedig az OpenDevelop nélkül is használhatják. A csomagok előzetes kiadások, és a kompatibilitás az alkalmazástól és a platformtól függ.

Az OpenAvalon Wiesław Šoltés három nyílt forráskódú projektjének, a LibreWPF-nek, a LibreWinFormsnak és a ProGPU-nak a kódját egyesíti, és hozzáadja saját tervezési munkánkat és javításainkat. Hálásak vagyunk ezekért a projektekért: átvesszük az új munkájukat, és felajánljuk nekik a módosításainkat. A csomagok neve `OpenAvalon.*`, és illeszkednek egymáshoz, ezért a programja csak ezekre hivatkozik.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [WPF- vagy Windows Forms-program futtatása minden rendszeren](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Hogyan rajzolódik a szöveg {#how-text-is-drawn}

Az elrendezés és a glifpozíciók az OpenAvalon saját grafikus motorjából származnak, ezért a sorok minden módban ugyanott törnek. Csak a glifek képpontjai térnek el. Származhatnak a rendszer raszterezőjéből, és akkor olyanok, mint ott más programok szövege, vagy az OpenAvalon saját raszterezőjéből (ProGPU), és akkor minden rendszeren ugyanolyanok.

Windowson ez az OpenAvalon saját renderelője által rajzolt ablakokra vonatkozik, ami választható mód. A közönséges WPF-ablakok ott a WPF saját renderelőjét használják.

| Rendszer | Mód | Mire jó | Korlátok | Hogyan kapható meg |
|---|---|---|---|---|
| Windows | **ClearType**, a DirectWrite-tal: a piros, zöld és kék lefedettsége külön számolódik | A legélesebb szöveg a hagyományos LCD-képernyőkön 100%-on, és amit a WPF-programok általában mutatnak | Nem átlátszó ablak kell hozzá. A szöveg nagyításakor, képernyőképeken is, színes élek látszanak | Alapértelmezett, ha a ClearType be van kapcsolva a Windowsban; `UseClearType` = `true` |
| Windows | **Szürkeárnyalatos**, a DirectWrite-tal: minden képpontra egy lefedettség | Nincsenek színes élek. Átlátszó ablakokon és gyorsítótárazott rétegeken is helyes. A WinUI megjelenése | 100%-on kissé lágyabb a ClearType-nál | Alapértelmezett, ha a ClearType ki van kapcsolva a Windowsban; `UseClearType` = `false` |
| macOS | **Core Text**, betűsimítással: minden képpontra egy lefedettség | Közel áll a natív Mac-programokhoz, kissé vastagabb szárakkal. Nincsenek színes élek. Kezeli a változó betűtípusokat | Másképp néz ki, mint ugyanaz a program más rendszereken | `UseNativeGlyphRasterization` = `true` |
| Linux, 64 bites | **FreeType**, hinting nélkül, kissé megerősített szárakkal | Közel áll más Linux-programokhoz | `libfreetype.so.6` szükséges. A változó betűtípusokat az OpenAvalon rajzolja | `UseNativeGlyphRasterization` = `true` |
| Mind | **Az OpenAvalon sajátja** | Minden rendszeren ugyanaz a megjelenés | Másképp néz ki, mint a rendszer többi programja | Alapértelmezett macOS-en és Linuxon; Windowson `UseNativeGlyphRasterization` = `false`. Egyelőre az egyetlen mód iPaden, Androidon és a böngészőben |

Melyiket válassza:

- **Windowson ne állítson semmit** egy szokásos asztali programnál. **Ott válassza a szürkeárnyalatost** átlátszó ablakokhoz, vagy ha képeket készít a programjáról.
- **Kapcsolja be a rendszer raszterezőjét** macOS-en és Linuxon, ha a programjának úgy kell kinéznie, mint a többinek ott. Az OpenDevelop mindkettőn így tesz; macOS-en a beállításaiban a **Szöveg rajzolása macOS-módra** kapcsolja ki.
- **Válassza az OpenAvalon sajátját**, ha mindenütt egyformán kell kinéznie.

### A mód beállítása {#set-the-text-mode}

A projektfájlban:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Vagy kódban, a `System.Windows.Media.ProGPU.ProGpuWpfTextRendering` osztállyal:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

A `UseNativeGlyphRasterization` ugyanezen a két módon állítható be. A változás az ablak következő kirajzolásakor látszik.

### Amikor másik mód veszi át {#when-another-mode-takes-over}

- Ahol a ClearType nem működhet, a szöveg szürkeárnyalatosan rajzolódik. A `UseClearType` Windowson kívül nem változtat semmit, és az ott ClearType-ot kérő szöveget maga az OpenAvalon rajzolja.
- Az OpenAvalon rajzolja azokat a glifeket, amelyeket a rendszer raszterezője nem: Windowson az elforgatott szöveget, macOS-en és Linuxon pedig a színes glifeket, valamint a 6 alatti vagy 48 feletti fizikai képpontos méreteket.
- Az elemen beállított `TextOptions.TextRenderingMode` felülírja a beállításokat.
- A `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` környezeti változó minden rendszeren kikapcsolja a rendszer raszterezőjét. Összehasonlításhoz használja.

Windowson a fejlesztők a módokat a DirectWrite-tal hasonlították össze, az Inter betűtípussal 12–24 képpontos méretben, 0-tól 255-ig terjedő skálán: a ClearType legfeljebb 4-gyel, a szürkeárnyalatos legfeljebb 2-vel, az OpenAvalon saját rajzolása átlagosan 13–36-tal tér el.

Ez a szakasz az OpenAvalon 12.0.0-preview.242-t írja le. macOS-en összeállítottam egy programot mindkét beállítással, de nem hasonlítottam össze a módokat az egyes rendszereken. A betűtípusok elérhetősége és a beviteli módszerek platformonként eltérnek. Az OpenDevelop szövegbeállításairól lásd: [Betűtípusok, színek és témák](/hu/manual/appearance#editor-font).

## WPF és Windows Forms egy programban {#wpf-and-windows-forms-in-one-program}

Egy program mindkét keretrendszert használhatja, és a tárházban van erre minta (`WpfWinFormsHello`). Az alattuk lévő rétegek egy részét megosztják, még nem mindet:

| Réteg | Állapot |
|---|---|
| Szöveg és renderelés | Közös: mindkét keretrendszer az `OpenAvalon.Rendering` és `OpenAvalon.Text` segítségével rajzol (betűtípusok, alakítás, gliffek raszterezése, formázott szöveg) |
| Beviteli módszer és fájlpárbeszédablakok | Közös: a kód egy példánya szolgálja ki a WPF-et és a Windows Formsot |
| WebView2 | Közös: a WPF és a Windows Forms vezérlői ugyanazon a WebView2 magon ülnek |
| Kisegítő lehetőségek macOS-en | Közös: egy híd a natív kisegítő API-khoz mindkettőt kiszolgálja |
| Futásidejű szerelvények | Közös: a `System.Private.Windows.Core` és az Accessibility egy példánya |
| Vágólap, valamint fogd és vidd más programokkal | A 12.0.0-preview.225 verziótól közös. Windowson a WPF megtartja a saját vágólapkódját |
| Ablakok és előugrók, monitorok, üzenet-, szín- és betűtípus-párbeszédablakok | Még nem közös: mindkét keretrendszernek saját van |
| `WindowsFormsHost` (Windows Forms a WPF-en belül) | Működik macOS-en és Linuxon (arm64, Wayland és X11). Windowson a beágyazott űrlap megjelenik a WPF-ablakban; a benne lévő bevitelt, fókuszt és átméretezést nem ellenőriztük |

Ezt a tárház támogatási mátrixából olvastam, és ehhez a laphoz nem futtattam a mintákat. „A formázott szöveg közös” a szövegrendszer tervezése; külön nem ellenőriztem.

## Egy nagy program minden nap használja {#used-every-day-by-a-large-program}

Az OpenDevelop egy nagy WPF-program: IDE dokkolással, kódszerkesztővel, tervezőkkel, terminállal, hibakeresővel és sok eszközablakkal. Az OpenAvalonon fut Windowson, macOS-en és Linuxon, és a saját tesztjei elindítják és vezérlik a valódi IDE-t: Windowson és Linuxon folyamatos integrációban futnak, macOS-en a fejlesztő saját Macjén. Az elrendezés, a bevitel, a szöveg, az előugrók vagy az ablakok problémája ezért először az OpenDevelopban jelentkezik, és az OpenAvalonban javítják. Ez több használat, mint amennyit egy keretrendszer saját mintái kapnak. Nem helyettesíti a saját program tesztelését minden célplatformon.

## Amit az OpenAvalon nyújt {#what-openavalon-provides}

A WPF- és Windows Forms-programok asztali futtatásán kívül az OpenAvalon a következőket nyújtja:

| Funkció | Mit ad Önnek | Állapot |
|---|---|---|
| XAML-forrásgenerátor | Kóddá fordítja az XAML-t, típusos kötési útvonalakkal, ahol meg van adva az adattípus | Windowson, macOS-en, Linuxon, iOS-en és Androidon futott |
| C#, Visual Basic és F# egyaránt | Az SDK mindháromnak megadja az indítási kódot. Az XAML-forrásgenerátor a Visual Basicet ugyanazzal a generátorral támogatja, amely Visual Basicet ír, az F#-ot pedig egy MSBuild-eszközzel. Az F#-útvonalon nincsenek C#-kifejezések és nincs hot reload | Az F#, valamint a generátorral és lefordított XAML-lel (BAML) készült Visual Basic minták megnyitják az ablakukat macOS-en, Windowson és Linuxon (x64 és ARM64). Azt, hogy helyesen rajzolnak, csak macOS-en ellenőriztük |
| NativeAOT | Lefordított XAML natív közzététellel a támogatott alkalmazásutakhoz | Prototípus Apple-chipes macOS-en; iOS-en egy alkalmazást előre lefordítottak, és szimulátoron, valamint egy iPaden futtattak; máshol tervben van. Nem minden WPF-funkció működik trimmeléssel vagy AOT-val |
| Mobil | iOS- és Android-fejek, amelyek egy közös alkalmazást futtatnak | A futtatások az iOS-szimulátoron és az Android-emulátoron történtek, így a telefonok előzetes állapotban vannak. A képkocka-ütemezést Android-eszközön és az aláírt áruházi összeállítást nem próbáltuk ki |
| Böngésző | Böngészős fej: ugyanaz a WPF-nézet egy WebGPU-vásznon WebAssemblyben, .NET 11-en, Mono AOT-val a közzétételhez. A bevitelt, a vágólapot, az érintést, az egérmutatót és a beviteli módszereket (TextCore-on keresztül) a lap továbbítja | Előzetes verzió. A fejben nincs kisegítő lehetőség, webnézet, nyomtatás, fájlpárbeszédablak és Windows Forms. Macen Chromiumban és Safariban, iPhone-on Safariban próbáltuk ki (az első képkocka körülbelül 12 másodperc után Mono AOT-val és Brotlival). A `wasm-tools` számításifeladat és WebGPU-t, valamint WebAssembly exnref-et támogató böngésző (Chrome 137 vagy újabb) szükséges. Nem próbáltuk ki: Firefox, valódi Android-telefon és GPU-val rendelkező Linux asztali gép. A böngészőben nincsenek rendszerbetűtípusok, ezért a kínai, japán vagy koreai alkalmazás a saját betűtípusát szolgálja ki |
| Webtartalom | A `WebBrowser` vezérlő a rendszer webnézetével | macOS-en, iOS-en és Androidon működik; Linuxon nem. Nincs `Document` tulajdonsága, és a lapja minden más fölött helyezkedik el, amit a WPF az ablakban rajzol |
| WebView2 | A WebView2 API a Microsoft névtereiben, `OpenAvalon.Web.WebView2.*` néven (Core, WPF, Windows Forms) a rendszer webnézete fölött. A Microsoft API-jának részhalmaza (a mag 127 típusából 37), ezért a kód csak akkor fordul le változtatás nélkül, ha ezt a részhalmazt használja. A WPF- és Windows Forms-os `WebBrowser` ezen fut | A preview.199 verziótól: macOS, az iOS-szimulátor, az Android-emulátor és a Windows (x64 és ARM64), sütikkel, gazdaobjektumokkal, engedélyekkel, letöltésekkel és új ablakokkal. Windowson a WPF-minta 42 ellenőrzésből 40-en megfelelt; a két sikertelen a letöltésekre vonatkozik, amelyek benne vannak, de nincsenek teljesen ellenőrizve. A Windows Forms-vezérlőt Windowson nem próbáltuk ki. Linuxhoz és böngészőhöz nincs háttérrendszer |
| Vágólap, valamint fogd és vidd | Szöveg, HTML, RTF, képek, fájlok és saját formátumok cseréje más programokkal, WPF-hez és Windows Formshoz | A 12.0.0-preview.225 verziótól Windowson, macOS-en és Linuxon. A más programokba és programokból való húzás telefonon és böngészőben nem működik. A korlátokat az [OpenAvalon megjegyzései](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) sorolják fel. Windowson egy WPF- és egy Windows Forms-programmal próbáltuk ki: kép beillesztése a Képmetsző eszközből, és fájl ejtése a Fájlkezelőből. A többi formátumot, a programból való kihúzást, a macOS-t és a Linuxot nem próbáltuk ki |
| Nyomtatás WPF-ben | CUPS macOS-en és Linuxon, a rendszer nyomtatási képernyője iOS-en és Androidon | Ezeken a rendszereken futott. A Windows Forms csak Windowson nyomtat |
| Kisegítő lehetőségek | Platformhidak a WPF automatizálási peereitől a natív kisegítő API-khoz | Windowson, macOS-en, iOS-en és Androidon részleges, Linuxon és böngészőben hiányzik. Még egyetlen képernyőolvasó sem minősítette. Tesztelje a támogatott kisegítő technológiával |
| `WindowsFormsHost` | Windows Forms beágyazása WPF-be | macOS-en és Linuxon (arm64) működik. Windowson a beágyazott űrlap megjelenik; a bevitelt, fókuszt és átméretezést nem ellenőriztük |

Az aktuális mintákról és a tesztelt konfigurációikról lásd az [OpenAvalon tárházát](https://github.com/lextudio/openavalon/tree/main/samples).

## Csomagok beszerzése {#get-the-packages}

Az [OpenAvalon-csomagok használata](use-openavalon.md) elmagyarázza a csomagforrást, az SDK verzióját és az XAML-forrásgenerátort.

## Probléma bejelentése {#report-a-problem}

Nyisson issue-t az [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) tárházban. Adja meg a csomag verzióját, az operációs rendszert és architektúrát, valamint egy kis programot, amely reprodukálja a problémát.
