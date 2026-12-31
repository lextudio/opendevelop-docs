# OpenDevelop, 2026 óta

## Az újrakezdés {#the-restart}

A LeXtudio 2026. július 3-án forkolta a SharpDevelopot. Az első commit, amelyet Lex Li ugyanazon a napon készített, az első projekteket .NET 11-re helyezte át, és megkezdte a Windows Forms eltávolítását. A fork megtartja a teljes Git-előzményeket, így a SharpDevelop csapatának munkája még látható benne.

A verziószámok is folytatódnak: az OpenDevelop első kiadása az 5.2 volt, a SharpDevelop 5.1 után.

Az OpenDevelop a SharpDevelopot folytatja, nem a MonoDevelopot. A MonoDevelop vonala külön halad tovább a dotdevelopban; lásd: [MonoDevelop, külön vonal](sharpdevelop.md#monodevelop-a-separate-line).

E vonal életben tartásának nehézségei a 2026-os újrakezdés előtt kezdődtek. A Microsoft 2020 januárjában befejezte nyilvános MonoDevelop-tárházának fejlesztését, és a közösség dotdevelop néven folytatta. A Microsoft később, 2023-ban bejelentette a Visual Studio for Mac kivezetését; a támogatás 2024-ben ért véget ([a Microsoft bejelentése](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Ezek külön események voltak, de az eszközcsaládra támaszkodó fejlesztők egyre szűkülő úttal találták szemben magukat. Lex Li a dotdevelopon dolgozott, mielőtt visszatért a SharpDevelop kódbázisához. A [GTK-korszerűsítése][gtk3] befejezetlen maradt, és a Mono-függőség az MSBuild frissítését is nehezítette. A hibakereső is korlát volt: a Microsoft a vsdbg licencét meghatározott termékekre korlátozta, ezért 2019-ben a Samsung nyílt forráskódú netcoredbg hibakeresőjét kötötte össze a MonoDevelopmal ([a saját beszámolója](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [a licenc magyarázata](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## Az UnoDevelop és a Project Roma {#unodevelop-and-project-roma}

A LeXtudio két korábbi kísérlete WPF helyett az [Uno Platformot](https://platform.uno) használta. Amikor elkezdődtek, még nem létezett nyílt forráskódú WPF macOS-re és Linuxra:

- A [Project Roma][roma] az ILSpyra és az Uno Platformra épülő szerelvényböngésző és visszafejtő volt Windowsra és macOS-re. 2026. augusztus 13-án archiválták, és jelzik, hogy az OpenDevelop lépett a helyébe. Az ikonja ma az [OpenDecompile](../tools/opendecompile.md) ikonja.
- Az [UnoDevelop][unodevelop] a SharpDevelop átültetése volt az Uno Platformra, 2026 júliusában indult. A MonoDevelop (T4 és a NuGet-bővítmények) és a XAML Studio MIT-licences kódját is használta. 2026. augusztus 30-án archiválták.

Wiesław Šoltés 2026. július 4-én jelentette be a LibreWPF-et ([bejelentés][librewpf-announce]). Ezzel a SharpDevelop WPF-es felhasználói felülete megmaradhatott, ezért az OpenDevelop a SharpDevelopot LibreWPF-re helyezte át, és néhány hétig a két projekt párhuzamosan futott. Az UnoDevelop [szinkronizációs naplójában][unosync] ez a szabály szerepel: „Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop” (a felhasználói felülettől független szolgáltatások és szerződések először az OpenDevelopba kerülnek, majd onnan csatolják vissza őket az UnoDevelopba). Így kerültek az OpenDevelopba azok a szolgáltatások, amelyek a Microsoft.Testing.Platformmal megtalálják és futtatják az egységteszteket, és a többi felhasználói felület nélküli szolgáltatást ugyanígy osztották meg. Ez a munka az OpenDevelopban maradt, amikor az UnoDevelop véget ért.

## Az út a platformfüggetlenség felé {#becoming-cross-platform}

A SharpDevelop windowsos program volt, mert a WPF csak ott fut. Az OpenDevelop a [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) és a [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms) segítségével fut macOS-en és Linuxon; ezek viszik el a WPF-et és a Windows Formsot ezekre a rendszerekre; lásd: [Felhasználóifelület-keretrendszer](../ui-framework/README.md).

A LibreWPF és a LibreWinForms Wiesław Šoltés projektjei. A LibreWPF megtartja a WPF felügyelt részét, például az elrendezést, a vezérlőket, az adatkötést és az XAML-t, a csak Windowson működő megjelenítést pedig a WebGPU-val rajzoló [ProGPU-ra][progpu] cseréli ([LibreWPF README][librewpf-arch]). Az első verziókban sok olyan hiba volt, amellyel egy IDE azonnal találkozik. 2026 júliusában Lex Li többek között a következőket jelentette: macOS-en meg nem nyíló almenük ([#1][lw1]), hiányzó ikonok ([#12][lw12]), dokkolható ablakok ([#26][lw26]) és ablakfókusz ([#43][lw43]). A LeXtudio az ilyen hibákat saját ágában javította, és javításokat ajánlott fel a felsőbb projektnek; Wiesław Šoltés beolvasztotta például 2026. augusztus 12-én a ProGPU vonalméretezési javítását ([#86][pg86]), 2026. október 11-én pedig a LibreWPF-be a kínai, japán és koreai tartalék betűtípusokat macOS-en ([#262][lw262]). 2026 augusztusában Lex Li elindította a LeXtudiónál az [OpenAvalont][openavalon]. Ez összehangolja a LibreWPF, a LibreWinForms és a ProGPU forrásait, és az OpenDevelop által használt, azonos verziójú OpenAvalon-csomagkészletet teszi közzé. Az OpenAvalon ágában lévő módosítások nem részei a felsőbb LibreWPF projektnek.

Más részeket a .NET világában ma használt eszközökre cseréltek:

- Roslyn az NRefactory helyett a C# és a Visual Basic megértéséhez;
- Microsoft.Testing.Platform a régi tesztfuttatók helyett;
- SharpDbg a Debug Adapter Protocolon keresztül a régi hibakereső helyett;
- saját folyamatukban futó tervezők, hogy az egyikben lévő hiba ne állítsa le az IDE-t.

A MonoDevelop is áttért az NRefactoryról a Roslynra, miután a Microsoft nyílt forráskódúvá tette a Roslynt (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, 16. fejezet; kínai nyelven).

A [SharpDbg][sharpdbg] Matt Parker nyílt forráskódú .NET-hibakeresője Windowsra, macOS-re és Linuxra, teljes egészében C#-ban írva. 2025 decemberében indult a saját IDE-jéhez, a SharpIDE-hez, és a változókat a `DebuggerDisplay` és a `DebuggerTypeProxy` alapján jeleníti meg. Az OpenDevelop a LeXtudio [forkját](https://github.com/lextudio/sharpdbg) használja saját módosításokkal. A LeXtudio első módosítása, amely elindítja a hibakeresendő programot, 2026. január 25-én került be a SharpDbgbe ([#6][sd6]); több későbbit Matt Parker maga valósított meg a fő ágon ([egy példa][sd65]).

A SharpIDE és az eredeti SharpDbg külön projektek maradnak. A LeXtudio SharpDbg-forkja az OpenDevelophoz adott hozzá funkciókat, többek között mobil hibakeresést és vegyes felügyelt/natív hibakeresést. A karbantartóik maguk választják meg a prioritásaikat; a [felsőbb tárház](https://github.com/MattParkerDev/sharpdbg) és a [fork](https://github.com/lextudio/sharpdbg) előzményei különállóak.

A visszafejtő az ILSpy motorja, az ILSpy csapatának munkája, amely a SharpDevelop csapat részeként indult.

Egyes részek a MonoDevelopból származnak, abból a projektből, amely annak idején a SharpDevelopból indult. A README a MonoDevelopot és a Visual Studio for Macet is azok között a projektek között nevezi meg, amelyekre az OpenDevelop épít ([README][readme]), a [harmadik felek közleményei][notices] pedig minden csomagot megneveznek a licencével együtt. A Visual Studio szerkesztő-API-ja, amelyet a Xamarin a Visual Studio for Macbe is elvitt (*.NET 传奇*, 1. kötet, 16. fejezet), a Microsoft MIT-licences forrásaiból készül; egy [műszaki jegyzet][editor-gap] felsorolja, mi hiányzik még. A dokkolható ablakok az Adolfo Marinucci által létrehozott [AvalonDockot][avalondock] használják, külön karbantartott forkban.

## Egy tágabb nyílt platform {#a-broader-open-platform}

A WPF-es munkaterület megtartása csak a kezdet volt. Az OpenAvalon ma egy `OpenAvalon.Sdk` csomagot és hozzá illő előzetes csomagokat tesz közzé, és egy választható XAML-forrásgenerátort ad hozzá. A példái között van egy macOS ARM64-es Native AOT-alkalmazás. A projekt rögzíti az eredményeket és az AOT-részhalmazon kívüli funkciókat is ([OpenAvalon README][openavalon]).

Az OpenDevelop újrafelhasználja a MonoDevelop munkáit, például a T4-összetevőket, és nyílt Microsoft-projektekre épít: a Roslynra, a Visual Studio szerkesztő-API-jára és a [CPS-illesztőkkel ellátott .NET projektrendszerre](https://github.com/lextudio/cps-shims). A hibakeresőket a Debug Adapter Protocolon keresztül kapcsolja össze. A választható [HTML nyelvi kiszolgáló](../manual/html-intellisense.md) a VS Code családból származik, és külön kell telepíteni. Ezek különálló projektek saját szerzőkkel, verziókkal és licencekkel, ez nem azt állítja, hogy a teljes Visual Studio nyílt forráskódú. A SharpDevelop munkaterületével együtt sokkal szélesebb alapot adtak a projektnek, mint a régi IDE puszta átültetése ([harmadik felek közleményei][notices]; [munka a szerkesztő-API-n][editor-gap]).

A munka túllépett az asztali gépen. A 2026 decemberi dokumentáció szerint az OpenDevelopnak van [Chromium-böngészős előzetes verziója](../features/mobile-and-web.md), miközben az IDE iPadre és Android-táblagépekre készülő változatai fejlesztés alatt állnak. Ez különbözik attól, amikor az asztali IDE-t használják iOS és Android *számára* készülő alkalmazások összeállítására és hibakeresésére ([mobilfejlesztés](../features/mobile.md)). A fejlesztés C#- és XAML Hot Reloadot, valamint [vegyes felügyelt/natív hibakeresést](../manual/debugging.md#native-code) is hozott; az utóbbit Windows x64-re dokumentáltuk, és ebben a módban letiltja a Hot Reloadot. A Hot Reload a céltól és a konfigurációtól függ; a böngészős előzetes verzió nem támogatja. A táblagépes és böngészős útnak saját kiadási és tesztelési korlátai vannak, amelyeket a hivatkozott lapok rögzítenek.

Lex Li vezeti az OpenAvalon fejlődését is: karbantartja a LibreWPF-forkot, és az OpenDevelop mellett összehangolja a kiadásokat. Így az IDE és a felhasználóifelület-alapja együtt módosítható. Számára ez a nyitottságról szóló döntés: a fejlesztőknek meg kell tudniuk vizsgálni, alakítani és karbantartani azokat a rétegeket, amelyektől eszközeik függnek. Véleménye szerint ez nagyobb szabadságot és rugalmasságot ad az OpenDevelop ökoszisztémájának, mint az Avalonia kereskedelmi ökoszisztémájára támaszkodni. Maga az Avalonia MIT-licences, ökoszisztémája viszont kereskedelmi eszközöket is tartalmaz; az egyes termékeknek saját licencük van. Az OpenDevelop válasza az, hogy egy nyílt IDE-t, hibakeresőt és felhasználóifelület-alapot hoz össze, és felelősséget vállal a folyamatos karbantartásukért.

Ez az együttes a .NET ökoszisztéma egy régóta fennálló hiányát pótolja. Nyílt forráskódú összetevők az OpenDevelop előtt is léteztek: a Samsung [netcoredbg](https://github.com/Samsung/netcoredbg) eszköze .NET-hibakeresőt adott, a MonoDevelophoz és a dotdevelophoz hasonló projektek pedig továbbvitték az IDE vonalát. Egy teljes, korszerű, platformfüggetlen .NET IDE építése és karbantartása vizsgálható hibakeresővel és felhasználóifelület-alappal mégis nehéz maradt, a Microsoft hibakeresője pedig, ahogy fentebb szerepel, csak meghatározott termékekhez használható. A SharpDbg és az OpenDevelop erre a korábbi munkára épít, és együtt segít betölteni a hiányt: az egyik egy önállóan fejleszthető hibakeresőt ad, a másik beépíti egy IDE-be a szerkesztő, a projektrendszer és a tervezők mellé.

A netcoredbg tempója is aggodalomra adott okot. Lex Li megítélése szerint a fejlesztése lelassult; amikor 2026 végén ellenőrizték az alapértelmezett ágak előzményeit, a netcoredbg legutóbbi felsorolt commitja június 19-i, a SharpDbgé pedig december 15-i volt ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Ezek a dátumok az akkori nyilvános commitokat írják le, nem a különbség okait, és nem jelentik ki, hogy bármelyik projekt véget ért volna. A LeXtudio SharpDbg-forkja külön folytatódott az OpenDevelop támogatására.

Ez a nyitottság gyakorlati igényre válaszol. Egy IDE-től függő csapatnak több kell annál, hogy futtatni tudja: amikor egy platform megváltozik, vagy egy hiba megakasztja a munkáját, szüksége van egy útra, hogy megértse a problémát, és használhatóan tartsa az eszközt. Az OpenDevelop és nyílt alapjai révén a fejlesztők megvizsgálhatják a kódot, javítást javasolhatnak, vagy a vonatkozó licencek szerint karbantarthatják saját módosításaikat. A munkához továbbra is emberek és tesztelés kell, és egy felsőbb karbantartó nem köteles minden hozzájárulást elfogadni. A cselekvés lehetősége azonban az eszköz értékének része, nem ráadás.

A Visual Studiónak, a Ridernek és a C# Dev Kitnek saját termékfeltételei vannak; a C# Dev Kit külön áll a nyílt forráskódú VS Code forrásától és a Microsoft C#-bővítményétől ([C# Dev Kit GYIK](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). Az OpenDevelop azért létezik, mert egy nyíltan karbantartható .NET IDE, amelyet nyílt hibakereső és felhasználóifelület-alap támogat, továbbra is szükséges az asztali, mobil- és böngészős fejlesztésben.

## Kiadások {#releases}

| Verzió | Dátum | Főbb változások |
|---|---|---|
| 5.2 | 2026. augusztus 13. | macOS és Linux, Roslyn, az új tesztplatform, ILSpy-integráció |
| 5.3 | 2026. augusztus 21. | HTML, CSS, JavaScript és TypeScript; tervezők saját folyamatban; a Visual Studio szerkesztő-API-ja |
| 5.4 | 2026. augusztus 28. | SDK a kiegészítőkhöz; tervezők MewUI-hoz és GTK 4-hez |
| 5.5 | 2026. szeptember 2. | Kísérleti Windows-összeállítások |
| 5.6 | 2026. október 17. | A tervező fejlesztései, jobb XAML-elemző a WPF-hez |
| 5.7 | 2026. október 30. | Beépített terminál; Linux-csomagok x64-re és ARM64-re |
| 5.8 | 2026. november 12. | Indítási profilok, Android- és iOS-alkalmazások hibakeresése, Eszközkezelő, új NuGet-ablak |
| 5.9 | 2026. november 15. | .NET 11-en fut; a későbbi frissítések Razor, `.editorconfig` és az OpenMono betűtípusok támogatását adták hozzá |
| 6.0 | 2026. december | Új [bővítmény-API](../extensibility/README.md); a SharpDevelopból örökölt kiegészítő-API elavult |

A [kiadások lapja](https://github.com/lextudio/OpenDevelop/releases) minden kiadás megjegyzéseit tartalmazza.

A 6.0 megváltoztatta, hogyan használja az OpenDevelop az ILSpyt: a szerelvény csak olvasható projektként nyílik meg a **Projektek** panelen, és töréspontokat állíthat be a visszafejtett kódban (egy kiadásjelölt [kiadási megjegyzései][rc10]). Ezek a megjegyzések a korlátokat is felsorolják. Szükséges hozzá a .NET 11-futtatókörnyezet, egy .NET 10-es projekthez pedig a beállításokban kiválasztott .NET 10 SDK. Linuxon „sok probléma lehet”. Egy visszafejtett .NET Standard-szerelvényből mentett projekt kézi módosításokra szorulhat, mielőtt összeállítható. A **Projektek** panel felsorolja a szerelvény névtereit, típusait és tagjait ([Szerelvény olvasása a forráskódja nélkül](../manual/assemblies.md)). A README szerint az OpenDevelop „még nem teljes értékű helyettesítője a Visual Studiónak vagy a Ridernek” ([README][readme]).

## Emberek és eszközök {#people-and-tools}

Lex Li indította el az OpenDevelopot a LeXtudiónál, de amin fut, annak nagy része mások munkája: a SharpDevelop csapaté, a MonoDevelop és a Visual Studio for Mac fejlesztőié, az ILSpy csapaté, Wiesław Šoltésé a LibreWPF, a LibreWinForms és a ProGPU kapcsán, Matt Parkeré a SharpDbg kapcsán, és a Roslyn csapaté. Minden projekt megtartja saját licencét és saját karbantartóit.

A munka MI-alapú kódolóeszközöket használ. A fejlesztést az Anthropic támogatja a Claude for Open Source programon keresztül ([README][readme]), és egyes commitok társszerzőként a Claude-ot nevezik meg, például egy ProGPU-javítás, amelytől az AvalonDock elforgatott automatikusan elrejtett fülei reagálni kezdtek a kattintásokra ([commit][pg-claude]). Egy ilyen sor azt mutatja, hogy egy eszköz segített; azt nem, hogy melyik sort ki írta. Az eszközök gyorsabbá teszik az ismeretlen kód olvasását és a módosítások kipróbálását; az irányt az emberek döntik el, és ők vizsgálják felül és tesztelik az eredményt.

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
