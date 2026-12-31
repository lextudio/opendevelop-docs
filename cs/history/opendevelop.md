# OpenDevelop, od roku 2026

## Restart {#the-restart}

LeXtudio vytvořilo fork SharpDevelopu 3. července 2026. První commit, který téhož dne provedl Lex Li, přesunul první projekty na .NET 11 a začal odstraňovat Windows Forms. Fork zachovává celou historii gitu, takže práce týmu SharpDevelop je v ní stále vidět.

Pokračují i čísla verzí: první vydání OpenDevelopu mělo číslo 5.2, po SharpDevelopu 5.1.

OpenDevelop pokračuje ve SharpDevelopu, ne v MonoDevelopu. Linie MonoDevelopu pokračuje samostatně v projektu dotdevelop; viz [MonoDevelop, samostatná linie](sharpdevelop.md#monodevelop-a-separate-line).

Potíže s udržením této linie při životě začaly ještě před restartem v roce 2026. Microsoft ukončil vývoj svého veřejného repozitáře MonoDevelop v lednu 2020 a komunita v něm pokračovala jako v dotdevelop. Microsoft později v roce 2023 oznámil ukončení Visual Studia pro Mac; podpora skončila v roce 2024 ([oznámení Microsoftu](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Šlo o samostatné události, ale vývojáři, kteří se na tuto rodinu nástrojů spoléhali, tak měli před sebou stále užší cestu. Lex Li pracoval na dotdevelopu, než se vrátil ke kódové základně SharpDevelopu. Jeho [modernizace na GTK][gtk3] zůstala nedokončená a závislost na Monu také ztěžovala aktualizaci MSBuild. Dalším omezením byl ladicí program: Microsoft omezil licenci svého vsdbg na určené produkty, proto Lex Li v roce 2019 připojil open-source netcoredbg od Samsungu k MonoDevelopu ([jeho popis](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [vysvětlení licence](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop a Project Roma {#unodevelop-and-project-roma}

Dva dřívější experimenty LeXtudia používaly místo WPF [Uno Platform](https://platform.uno). Když začínaly, neexistovalo žádné open-source WPF pro macOS a Linux:

- [Project Roma][roma] byl prohlížeč sestavení a dekompilátor postavený na ILSpy a Uno Platform pro Windows a macOS. Byl archivován 13. srpna 2026 a je označen jako nahrazený OpenDevelopem. Jeho ikona je nyní ikonou [OpenDecompile](../tools/opendecompile.md).
- [UnoDevelop][unodevelop] byl port SharpDevelopu na Uno Platform, zahájený v červenci 2026. Také používal kód pod licencí MIT z MonoDevelopu (T4 a rozšíření NuGet) a z XAML Studia. Byl archivován 30. srpna 2026.

Wiesław Šoltés oznámil LibreWPF 4. července 2026 ([oznámení][librewpf-announce]). Díky němu mohlo uživatelské rozhraní SharpDevelopu ve WPF zůstat, takže OpenDevelop přesunul SharpDevelop na LibreWPF a oba projekty několik týdnů běžely vedle sebe. [Synchronizační deník][unosync] UnoDevelopu má pravidlo „Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop“. Tak se do OpenDevelopu dostaly služby, které hledají a spouštějí testy jednotek pomocí Microsoft.Testing.Platform, a stejným způsobem se sdílely i další služby bez uživatelského rozhraní. Tato práce v OpenDevelopu zůstala i po ukončení UnoDevelopu.

## Cesta k multiplatformnosti {#becoming-cross-platform}

SharpDevelop byl program pro Windows, protože WPF běží jen tam. OpenDevelop běží v macOS a Linuxu s [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) a [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), které do těchto systémů přinášejí WPF a Windows Forms; viz [Framework uživatelského rozhraní](../ui-framework/README.md).

LibreWPF a LibreWinForms jsou projekty Wiesława Šoltése. LibreWPF zachovává spravovanou část WPF, například rozložení, ovládací prvky, vazby a XAML, a vykreslování dostupné jen ve Windows nahrazuje knihovnou [ProGPU][progpu], která kreslí pomocí WebGPU ([README LibreWPF][librewpf-arch]). První verze měly mnoho chyb, na které IDE narazí okamžitě. V červenci 2026 Lex Li mimo jiné nahlásil podnabídky, které se v macOS neotevíraly ([#1][lw1]), chybějící ikony ([#12][lw12]), dokovací okna ([#26][lw26]) a fokus oken ([#43][lw43]). LeXtudio takové chyby opravilo ve vlastní větvi a opravy nabídlo původním projektům; Wiesław Šoltés sloučil například opravu škálování čar v ProGPU 12. srpna 2026 ([#86][pg86]) a náhradní písma pro čínštinu, japonštinu a korejštinu v macOS v LibreWPF 11. října 2026 ([#262][lw262]). V srpnu 2026 založil Lex Li v LeXtudiu projekt [OpenAvalon][openavalon]. Ten koordinuje zdrojové kódy LibreWPF, LibreWinForms a ProGPU a publikuje sadu balíčků OpenAvalon sladěných verzí, kterou používá OpenDevelop. Změny ve větvi OpenAvalonu nejsou součástí původního LibreWPF.

Další části nahradily nástroje, které svět .NET používá dnes:

- Roslyn místo NRefactory pro porozumění C# a Visual Basic;
- Microsoft.Testing.Platform místo starých spouštěčů testů;
- SharpDbg přes Debug Adapter Protocol místo starého ladicího programu;
- návrháři, kteří běží ve vlastních procesech, takže chyba v jednom nezastaví IDE.

I MonoDevelop přešel z NRefactory na Roslyn poté, co Microsoft Roslyn uvolnil jako open source (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, kapitola 16; v čínštině).

[SharpDbg][sharpdbg] je open-source ladicí program .NET pro Windows, macOS a Linux od Matta Parkera, napsaný celý v C#. Vznikl v prosinci 2025 pro jeho vlastní IDE SharpIDE a zobrazuje proměnné s `DebuggerDisplay` a `DebuggerTypeProxy`. OpenDevelop používá [fork](https://github.com/lextudio/sharpdbg) od LeXtudia s vlastními změnami. První změna od LeXtudia, která spouští laděný program, byla do SharpDbg sloučena 25. ledna 2026 ([#6][sd6]); několik pozdějších implementoval Matt Parker do hlavní větve sám ([příklad][sd65]).

SharpIDE a původní SharpDbg zůstávají samostatnými projekty. Fork SharpDbg od LeXtudia přidal funkce pro OpenDevelop, včetně ladění mobilních aplikací a smíšeného spravovaného a nativního ladění. Jejich správci si volí vlastní priority; [původní repozitář](https://github.com/MattParkerDev/sharpdbg) a [fork](https://github.com/lextudio/sharpdbg) mají oddělenou historii.

Dekompilátorem je engine ILSpy, dílo týmu ILSpy, který začínal jako součást týmu SharpDevelop.

Některé části pocházejí z MonoDevelopu, projektu, který kdysi vzešel ze SharpDevelopu. README jmenuje MonoDevelop a Visual Studio pro Mac mezi projekty, na nichž OpenDevelop staví ([README][readme]), a [oznámení třetích stran][notices] uvádějí každý balíček s jeho licencí. Rozhraní API editoru Visual Studia, které Xamarin přenesl i do Visual Studia pro Mac (*.NET 传奇*, díl 1, kapitola 16), je sestaveno ze zdrojových kódů Microsoftu pod licencí MIT; co stále chybí, uvádí [technická poznámka][editor-gap]. Dokovací okna používají [AvalonDock][avalondock], který vytvořil Adolfo Marinucci, ve forku spravovaném samostatně.

## Širší otevřená platforma {#a-broader-open-platform}

Zachování pracovního prostředí ve WPF bylo jen začátkem. OpenAvalon nyní publikuje `OpenAvalon.Sdk` a odpovídající balíčky ve verzi Preview a přidává volitelný zdrojový generátor XAML. Mezi jeho příklady patří aplikace Native AOT pro macOS ARM64. Projekt zaznamenává výsledky i funkce mimo tuto podmnožinu AOT ([README OpenAvalon][openavalon]).

OpenDevelop znovu využívá práci MonoDevelopu, například komponenty T4, a staví na otevřených projektech Microsoftu: Roslyn, rozhraní API editoru Visual Studia a [projektovém systému .NET s shimy CPS](https://github.com/lextudio/cps-shims). Ladicí programy připojuje pomocí Debug Adapter Protocol. Volitelný [jazykový server HTML](../manual/html-intellisense.md) pochází z rodiny VS Code a instaluje se samostatně. Jde o různé projekty s vlastními autory, verzemi a licencemi, ne o tvrzení, že celé Visual Studio je open source. Spolu s pracovním prostředím SharpDevelopu daly projektu mnohem širší základ než pouhý port starého IDE ([oznámení třetích stran][notices]; [práce na rozhraní API editoru][editor-gap]).

Práce přesáhla desktop. Jak bylo zdokumentováno v prosinci 2026, OpenDevelop má [verzi Preview pro prohlížeče na bázi Chromia](../features/mobile-and-web.md), zatímco sestavení IDE pro iPad a tablety s Androidem jsou ve vývoji. To je něco jiného než používat desktopové IDE k sestavování a ladění aplikací *pro* iOS a Android ([mobilní vývoj](../features/mobile.md)). Vývoj přinesl také C# Hot Reload a XAML Hot Reload a [smíšené spravované a nativní ladění](../manual/debugging.md#native-code); to druhé je zdokumentováno pro Windows x64 a v tomto režimu vypíná Hot Reload. Hot Reload závisí na cíli a konfiguraci; verze Preview v prohlížeči ho nepodporuje. Cesta pro tablety a prohlížeč má vlastní omezení vydávání a testování, zaznamenaná na odkazovaných stránkách.

Lex Li také vede vývoj OpenAvalonu, spravuje fork LibreWPF a koordinuje vydání spolu s OpenDevelopem. Díky tomu je možné měnit IDE a jeho základ uživatelského rozhraní společně. Pro Lexe Li je to volba otevřenosti: vývojáři by měli mít možnost prohlížet, upravovat a udržovat vrstvy, na nichž jejich nástroje závisejí. Podle Lexe Li to ekosystému OpenDevelopu dává větší svobodu a flexibilitu než spoléhání na komerční ekosystém Avalonia. Samotné Avalonia je licencováno pod MIT, ale jeho ekosystém zahrnuje komerční nástroje; jednotlivé produkty mají vlastní licence. Odpovědí OpenDevelopu je spojit otevřené IDE, ladicí program a základ uživatelského rozhraní a převzít odpovědnost za jejich průběžnou údržbu.

Tato kombinace zaplňuje dlouhodobou mezeru v ekosystému .NET. Open-source komponenty existovaly ještě před OpenDevelopem: [netcoredbg](https://github.com/Samsung/netcoredbg) od Samsungu poskytoval ladicí program .NET a projekty jako MonoDevelop a dotdevelop nesly linii IDE dál. Vytvořit a udržovat úplné, moderní, multiplatformní IDE pro .NET s prohlédnutelným ladicím programem a základem uživatelského rozhraní však zůstávalo obtížné a ladicí program Microsoftu je, jak bylo řečeno výše, jen pro určené produkty. SharpDbg a OpenDevelop navazují na tuto dřívější práci a společně pomáhají mezeru zaplnit: jeden dodává ladicí program, který se může vyvíjet nezávisle, druhý ho přináší do IDE spolu s editorem, systémem projektů a návrháři.

Znepokojení vyvolávalo i tempo netcoredbg. Podle hodnocení Lexe Li se jeho vývoj zpomalil; když se na konci roku 2026 zkontrolovala historie výchozích větví, poslední uvedený commit netcoredbg měl datum 19. června, zatímco SharpDbg 15. prosince ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Tato data popisují veřejné commity k tomuto okamžiku, ne důvody rozdílu, a nejsou prohlášením, že některý z projektů skončil. Fork SharpDbg od LeXtudia pokračoval samostatně na podporu OpenDevelopu.

Tato otevřenost odpovídá na praktickou potřebu. Tým, který je závislý na IDE, potřebuje víc než jen způsob, jak ho spustit: když se změní platforma nebo chyba zablokuje jeho práci, potřebuje cestu, jak problému porozumět a udržet nástroj použitelný. U OpenDevelopu a jeho otevřených základů mohou vývojáři prohlížet kód, navrhnout opravu nebo udržovat vlastní změny podle příslušných licencí. Práce stále vyžaduje lidi a testování a původní správce není povinen přijmout každý příspěvek. Možnost jednat je však součástí hodnoty nástroje, ne funkcí navíc.

Visual Studio, Rider a C# Dev Kit mají vlastní produktové podmínky; C# Dev Kit je oddělený od open-source kódu VS Code a rozšíření C# od Microsoftu ([nejčastější dotazy k C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop existuje proto, že otevřeně udržovatelné IDE pro .NET, podporované otevřeným ladicím programem a základem uživatelského rozhraní, je stále potřeba při vývoji pro desktop, mobilní zařízení i prohlížeč.

## Vydání {#releases}

| Verze | Datum | Hlavní změny |
|---|---|---|
| 5.2 | 13. srpna 2026 | macOS a Linux, Roslyn, nová testovací platforma, integrace ILSpy |
| 5.3 | 21. srpna 2026 | HTML, CSS, JavaScript a TypeScript; návrháři ve vlastních procesech; rozhraní API editoru Visual Studia |
| 5.4 | 28. srpna 2026 | SDK pro doplňky; návrháři pro MewUI a GTK 4 |
| 5.5 | 2. září 2026 | Experimentální sestavení pro Windows |
| 5.6 | 17. října 2026 | Vylepšení návrhářů, lepší parser XAML pro WPF |
| 5.7 | 30. října 2026 | Integrovaný terminál; balíčky pro Linux na x64 a ARM64 |
| 5.8 | 12. listopadu 2026 | Spouštěcí profily, ladění aplikací pro Android a iOS, Správce zařízení, nové okno NuGet |
| 5.9 | 15. listopadu 2026 | Běží na .NET 11; pozdější aktualizace přidaly Razor, `.editorconfig` a písma OpenMono |
| 6.0 | prosinec 2026 | Nové [rozhraní API pro rozšíření](../extensibility/README.md); rozhraní API pro doplňky zděděné po SharpDevelopu je zastaralé |

Na [stránce vydání](https://github.com/lextudio/OpenDevelop/releases) jsou poznámky ke každému vydání.

Verze 6.0 změnila způsob, jakým OpenDevelop používá ILSpy: sestavení se otevře jako projekt jen pro čtení v panelu **Projekty** a v dekompilovaném kódu můžete nastavovat zarážky ([poznámky k vydání][rc10] kandidáta na vydání). Tyto poznámky uvádějí i jeho omezení. Potřebuje modul runtime .NET 11 a projekt .NET 10 potřebuje sadu .NET 10 SDK zvolenou v možnostech. V Linuxu „there can be many issues“. Projekt uložený z dekompilovaného sestavení .NET Standard může před sestavením vyžadovat ruční úpravy. Panel **Projekty** uvádí obory názvů, typy a členy sestavení ([Čtení sestavení bez zdrojového kódu](../manual/assemblies.md)). README říká, že OpenDevelop „is not yet a complete replacement for Visual Studio or Rider“ ([README][readme]).

## Lidé a nástroje {#people-and-tools}

Lex Li založil OpenDevelop v LeXtudiu, ale většina toho, na čem běží, je práce jiných: týmu SharpDevelop, vývojářů MonoDevelopu a Visual Studia pro Mac, týmu ILSpy, Wiesława Šoltése za LibreWPF, LibreWinForms a ProGPU, Matta Parkera za SharpDbg a týmu Roslyn. Každý projekt si ponechává vlastní licenci a vlastní správce.

Při práci se používají programovací nástroje s umělou inteligencí. Vývoj podporuje Anthropic prostřednictvím programu Claude for Open Source ([README][readme]) a některé commity uvádějí Claude jako spoluautora, například oprava ProGPU, díky níž otočené automaticky skrývané karty AvalonDocku začaly reagovat na kliknutí ([commit][pg-claude]). Takový řádek ukazuje, že nástroj pomohl; neukazuje, kdo napsal který řádek. Nástroje zrychlují čtení neznámého kódu a zkoušení změn; lidé určují směr a výsledek kontrolují a testují.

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
