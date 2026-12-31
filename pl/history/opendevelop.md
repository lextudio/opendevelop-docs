# OpenDevelop, od 2026 r.

## Ponowny start {#the-restart}

LeXtudio utworzyło rozwidlenie SharpDevelop 3 lipca 2026 r. Pierwszy commit, autorstwa Lexa Li tego samego dnia, przeniósł pierwsze projekty na .NET 11 i zaczął usuwać Windows Forms. Rozwidlenie zachowuje całą historię git, więc praca zespołu SharpDevelop nadal jest w niej widoczna.

Numery wersji także są kontynuowane: pierwszym wydaniem OpenDevelop było 5.2, po SharpDevelop 5.1.

OpenDevelop jest kontynuacją SharpDevelop, a nie MonoDevelop. Linia MonoDevelop rozwija się osobno w dotdevelop; zobacz [MonoDevelop, osobna linia](sharpdevelop.md#monodevelop-a-separate-line).

Trudności z utrzymaniem tej linii przy życiu zaczęły się przed ponownym startem w 2026 r. Microsoft zakończył rozwój swojego publicznego repozytorium MonoDevelop w styczniu 2020 r., a społeczność kontynuowała je jako dotdevelop. Później, w 2023 r., Microsoft ogłosił wycofanie Visual Studio for Mac; wsparcie zakończyło się w 2024 r. ([ogłoszenie Microsoftu](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Były to osobne zdarzenia, ale programistom polegającym na tej rodzinie narzędzi pozostawiły coraz węższą drogę naprzód. Lex Li pracował nad dotdevelop, zanim wrócił do bazy kodu SharpDevelop. Jego [modernizacja GTK][gtk3] pozostała niedokończona, a zależność od Mono utrudniała też aktualizację MSBuild. Kolejnym ograniczeniem był debuger: Microsoft ograniczył licencję vsdbg do określonych produktów, więc w 2019 r. Lex Li podłączył do MonoDevelop debuger netcoredbg firmy Samsung o otwartym kodzie źródłowym ([jego relacja](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [wyjaśnienie licencji](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop i Project Roma {#unodevelop-and-project-roma}

Dwa wcześniejsze eksperymenty LeXtudio używały [Uno Platform](https://platform.uno) zamiast WPF. Gdy powstawały, nie było WPF z otwartym kodem źródłowym dla macOS i Linux:

- [Project Roma][roma] był przeglądarką zestawów i dekompilatorem zbudowanym na ILSpy i Uno Platform dla Windows i macOS. Zarchiwizowano go 13 sierpnia 2026 r. i oznaczono jako zastąpiony przez OpenDevelop. Jego ikona jest teraz ikoną [OpenDecompile](../tools/opendecompile.md).
- [UnoDevelop][unodevelop] był przeniesieniem SharpDevelop na Uno Platform, rozpoczętym w lipcu 2026 r. Korzystał też z kodu na licencji MIT z MonoDevelop (T4 i rozszerzenia NuGet) oraz z XAML Studio. Zarchiwizowano go 30 sierpnia 2026 r.

Wiesław Šoltés ogłosił LibreWPF 4 lipca 2026 r. ([ogłoszenie][librewpf-announce]). Dzięki niemu interfejs użytkownika WPF SharpDevelop mógł pozostać, więc OpenDevelop przeniósł SharpDevelop na LibreWPF i przez kilka tygodni oba projekty działały obok siebie. [Rejestr synchronizacji][unosync] UnoDevelop zawiera regułę „Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop” (najpierw przenieś usługi i kontrakty bez interfejsu użytkownika do OpenDevelop, a potem podłącz je z powrotem do UnoDevelop). Tak usługi, które znajdują i uruchamiają testy jednostkowe z Microsoft.Testing.Platform, trafiły do OpenDevelop, a inne usługi bez interfejsu użytkownika współdzielono w ten sam sposób. Ta praca pozostała w OpenDevelop po zakończeniu UnoDevelop.

## Stawanie się wieloplatformowym {#becoming-cross-platform}

SharpDevelop był programem dla Windows, ponieważ WPF działa tylko tam. OpenDevelop działa w systemach macOS i Linux dzięki [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) i [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), które wnoszą WPF i Windows Forms do tych systemów; zobacz [Platforma interfejsu użytkownika](../ui-framework/README.md).

LibreWPF i LibreWinForms to projekty Wiesława Šoltésa. LibreWPF zachowuje zarządzaną część WPF, taką jak układ, kontrolki, powiązania i XAML, a renderowanie dostępne tylko w Windows zastępuje [ProGPU][progpu], które rysuje za pomocą WebGPU ([plik README LibreWPF][librewpf-arch]). Pierwsze wersje miały wiele usterek, na które środowisko IDE natrafia od razu. W lipcu 2026 r. Lex Li zgłosił między innymi podmenu, które nie otwierały się w macOS ([#1][lw1]), brakujące ikony ([#12][lw12]), okna dokowane ([#26][lw26]) i fokus okien ([#43][lw43]). LeXtudio naprawiało takie usterki we własnej gałęzi i proponowało poprawki projektowi źródłowemu; Wiesław Šoltés scalił na przykład poprawkę skalowania linii w ProGPU 12 sierpnia 2026 r. ([#86][pg86]) i zastępcze czcionki dla chińskiego, japońskiego i koreańskiego w macOS w LibreWPF 11 października 2026 r. ([#262][lw262]). W sierpniu 2026 r. Lex Li rozpoczął w LeXtudio [OpenAvalon][openavalon]. Koordynuje on kod źródłowy LibreWPF, LibreWinForms i ProGPU i publikuje zestaw pakietów OpenAvalon o zgodnych wersjach, używany przez OpenDevelop. Zmiany w gałęzi OpenAvalon nie są częścią źródłowego LibreWPF.

Inne części zastąpiono narzędziami, których świat .NET używa dzisiaj:

- Roslyn zamiast NRefactory do rozumienia C# i Visual Basic;
- Microsoft.Testing.Platform zamiast starych programów uruchamiających testy;
- SharpDbg przez Debug Adapter Protocol zamiast starego debugera;
- projektantów działających we własnych procesach, dzięki czemu usterka jednego z nich nie zatrzymuje środowiska IDE.

MonoDevelop także przeszedł z NRefactory na Roslyn po tym, jak Microsoft udostępnił Roslyn jako otwarte oprogramowanie (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, rozdział 16; po chińsku).

[SharpDbg][sharpdbg] to debuger .NET z otwartym kodem źródłowym dla Windows, macOS i Linux autorstwa Matta Parkera, napisany w całości w C#. Powstał w grudniu 2025 r. dla jego własnego środowiska IDE, SharpIDE, i pokazuje zmienne z `DebuggerDisplay` i `DebuggerTypeProxy`. OpenDevelop używa [rozwidlenia](https://github.com/lextudio/sharpdbg) LeXtudio z własnymi zmianami. Pierwsza zmiana od LeXtudio, która uruchamia program do debugowania, została scalona z SharpDbg 25 stycznia 2026 r. ([#6][sd6]); kilka późniejszych Matt Parker sam zaimplementował w gałęzi głównej ([przykład][sd65]).

SharpIDE i oryginalny SharpDbg pozostają osobnymi projektami. Rozwidlenie SharpDbg od LeXtudio dodało funkcje dla OpenDevelop, w tym debugowanie mobilne i mieszane debugowanie kodu zarządzanego i natywnego. Ich opiekunowie sami ustalają priorytety; [repozytorium źródłowe](https://github.com/MattParkerDev/sharpdbg) i [rozwidlenie](https://github.com/lextudio/sharpdbg) mają osobne historie.

Dekompilatorem jest silnik ILSpy, dzieło zespołu ILSpy, który powstał jako część zespołu SharpDevelop.

Niektóre części pochodzą z MonoDevelop, projektu, który kiedyś wyrósł z SharpDevelop. Plik README wymienia MonoDevelop i Visual Studio for Mac wśród projektów, na których opiera się OpenDevelop ([README][readme]), a [informacje o komponentach innych firm][notices] podają każdy pakiet wraz z licencją. Interfejs API edytora Visual Studio, który Xamarin także wniósł do Visual Studio for Mac (*.NET 传奇*, tom 1, rozdział 16), jest budowany ze źródeł Microsoftu na licencji MIT; [notatka techniczna][editor-gap] wymienia, czego wciąż brakuje. Okna dokowane korzystają z [AvalonDock][avalondock], stworzonego przez Adolfa Marinucciego, w osobno utrzymywanym rozwidleniu.

## Szersza otwarta platforma {#a-broader-open-platform}

Zachowanie środowiska pracy WPF było dopiero początkiem. OpenAvalon publikuje teraz `OpenAvalon.Sdk` i pasujące pakiety w wersji zapoznawczej oraz dodaje opcjonalny generator źródeł XAML. Jego przykłady obejmują aplikację Native AOT dla macOS ARM64. Projekt opisuje zarówno wyniki, jak i funkcje spoza tego podzbioru AOT ([README OpenAvalon][openavalon]).

OpenDevelop wykorzystuje ponownie prace MonoDevelop, takie jak komponenty T4, i opiera się na otwartych projektach Microsoftu: Roslyn, interfejsie API edytora Visual Studio i [systemie projektów .NET z warstwami CPS](https://github.com/lextudio/cps-shims). Łączy debugery za pomocą Debug Adapter Protocol. Jego opcjonalny [serwer językowy HTML](../manual/html-intellisense.md) pochodzi z rodziny VS Code i jest instalowany osobno. To odrębne projekty z własnymi autorami, wersjami i licencjami, a nie twierdzenie, że cały Visual Studio ma otwarty kod źródłowy. Razem ze środowiskiem pracy SharpDevelop dały projektowi znacznie szerszą podstawę niż samo przeniesienie starego środowiska IDE ([informacje o komponentach innych firm][notices]; [prace nad interfejsem API edytora][editor-gap]).

Prace wyszły poza komputery stacjonarne. Jak udokumentowano w grudniu 2026 r., OpenDevelop ma [wersję zapoznawczą dla przeglądarek opartych na Chromium](../features/mobile-and-web.md), a kompilacje środowiska IDE dla iPada i tabletów z Androidem są w trakcie tworzenia. To coś innego niż używanie klasycznego środowiska IDE do budowania i debugowania aplikacji *dla* iOS i Androida ([tworzenie aplikacji mobilnych](../features/mobile.md)). Rozwój przyniósł też Hot Reload dla C# i XAML oraz [mieszane debugowanie kodu zarządzanego i natywnego](../manual/debugging.md#native-code); to ostatnie jest udokumentowane dla Windows x64 i wyłącza w tym trybie Hot Reload. Hot Reload zależy od platformy docelowej i konfiguracji; wersja zapoznawcza w przeglądarce go nie obsługuje. Ścieżki dla tabletów i przeglądarek mają własne ograniczenia wydawnicze i testowe, opisane na podlinkowanych stronach.

Lex Li kieruje też rozwojem OpenAvalon, utrzymując rozwidlenie LibreWPF i koordynując wydania równolegle z OpenDevelop. Dzięki temu można zmieniać środowisko IDE i jego podstawę interfejsu użytkownika razem. Jest to dla Lexa Li wybór na rzecz otwartości: programiści powinni móc sprawdzać, dostosowywać i utrzymywać warstwy, od których zależą ich narzędzia. W ocenie Lexa Li daje to ekosystemowi OpenDevelop więcej swobody i elastyczności niż poleganie na komercyjnym ekosystemie Avalonia. Sama Avalonia ma licencję MIT, natomiast jej ekosystem obejmuje narzędzia komercyjne; poszczególne produkty mają własne licencje. Odpowiedzią OpenDevelop jest połączenie otwartego środowiska IDE, debugera i podstawy interfejsu użytkownika przy jednoczesnym wzięciu odpowiedzialności za ich dalsze utrzymanie.

To połączenie wypełnia od dawna istniejącą lukę w ekosystemie .NET. Komponenty o otwartym kodzie źródłowym istniały przed OpenDevelop: [netcoredbg](https://github.com/Samsung/netcoredbg) firmy Samsung zapewniał debuger .NET, a projekty takie jak MonoDevelop i dotdevelop rozwijały linię środowiska IDE. Jednak zbudowanie i utrzymanie kompletnego, nowoczesnego, wieloplatformowego środowiska IDE dla .NET z debugerem i podstawą interfejsu użytkownika, które można sprawdzić, pozostawało trudne, a debuger Microsoftu jest, jak wspomniano wyżej, przeznaczony tylko dla określonych produktów. SharpDbg i OpenDevelop opierają się na tej wcześniejszej pracy i razem pomagają wypełnić lukę: jeden dostarcza debuger, który może rozwijać się niezależnie, a drugi włącza go do środowiska IDE obok edytora, systemu projektów i projektantów.

Niepokoiło też tempo rozwoju netcoredbg. W ocenie Lexa Li jego rozwój zwolnił; gdy pod koniec 2026 r. sprawdzono historie gałęzi domyślnych, najnowszy commit netcoredbg był datowany na 19 czerwca, a SharpDbg na 15 grudnia ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Daty te opisują publiczne commity w tamtym momencie, a nie przyczyny różnicy ani stwierdzenie, że którykolwiek z projektów się zakończył. Rozwidlenie SharpDbg od LeXtudio było dalej rozwijane osobno, aby wspierać OpenDevelop.

Ta otwartość odpowiada na praktyczną potrzebę. Zespół zależny od środowiska IDE potrzebuje czegoś więcej niż sposobu na jego uruchomienie: gdy platforma się zmienia lub defekt blokuje pracę, potrzebuje drogi do zrozumienia problemu i utrzymania narzędzia w użyciu. Dzięki OpenDevelop i jego otwartym fundamentom programiści mogą sprawdzić kod, zaproponować poprawkę lub utrzymywać własne zmiany na obowiązujących licencjach. Praca nadal wymaga ludzi i testów, a opiekun projektu źródłowego nie ma obowiązku przyjmować każdego wkładu. Jednak możliwość działania jest częścią wartości narzędzia, a nie dodatkową funkcją.

Visual Studio, Rider i C# Dev Kit mają własne warunki licencyjne; C# Dev Kit jest oddzielny od otwartego kodu źródłowego VS Code i rozszerzenia C# firmy Microsoft ([często zadawane pytania o C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop istnieje, ponieważ otwarcie utrzymywalne środowisko IDE dla .NET, wspierane przez otwarty debuger i podstawę interfejsu użytkownika, pozostaje potrzebne w tworzeniu aplikacji na komputery, urządzenia mobilne i przeglądarki.

## Wydania {#releases}

| Wersja | Data | Główne zmiany |
|---|---|---|
| 5.2 | 13 sierpnia 2026 | macOS i Linux, Roslyn, nowa platforma testowa, integracja z ILSpy |
| 5.3 | 21 sierpnia 2026 | HTML, CSS, JavaScript i TypeScript; projektanci we własnych procesach; interfejs API edytora Visual Studio |
| 5.4 | 28 sierpnia 2026 | Zestaw SDK dla dodatków; projektanci dla MewUI i GTK 4 |
| 5.5 | 2 września 2026 | Eksperymentalne kompilacje dla Windows |
| 5.6 | 17 października 2026 | Ulepszenia projektanta, lepszy analizator XAML dla WPF |
| 5.7 | 30 października 2026 | Zintegrowany terminal; pakiety dla Linux x64 i ARM64 |
| 5.8 | 12 listopada 2026 | Profile uruchamiania, debugowanie aplikacji na Androida i iOS, Menedżer urządzeń, nowe okno NuGet |
| 5.9 | 15 listopada 2026 | Działa na .NET 11; późniejsze aktualizacje dodały Razor, `.editorconfig` i czcionki OpenMono |
| 6.0 | grudzień 2026 | Nowy [interfejs API rozszerzeń](../extensibility/README.md); interfejs API dodatków odziedziczony po SharpDevelop jest przestarzały |

[Strona wydań](https://github.com/lextudio/OpenDevelop/releases) zawiera informacje o każdym wydaniu.

Wersja 6.0 zmieniła sposób, w jaki OpenDevelop korzysta z ILSpy: zestaw otwiera się jako projekt tylko do odczytu w panelu **Projekty** i można ustawiać punkty przerwania w zdekompilowanym kodzie ([informacje o wydaniu][rc10] kandydata do wydania). Informacje te wymieniają też ograniczenia. Potrzebne jest środowisko uruchomieniowe .NET 11, a projekt .NET 10 wymaga zestawu .NET 10 SDK wybranego w opcjach. W systemie Linux „może być wiele problemów”. Projekt zapisany z zdekompilowanego zestawu .NET Standard może wymagać ręcznych zmian, zanim się zbuduje. Panel **Projekty** wymienia przestrzenie nazw, typy i składowe zestawu ([Czytanie zestawu bez jego kodu źródłowego](../manual/assemblies.md)). Plik README mówi, że OpenDevelop „nie jest jeszcze pełnym zamiennikiem Visual Studio ani Ridera” ([README][readme]).

## Ludzie i narzędzia {#people-and-tools}

Lex Li rozpoczął OpenDevelop w LeXtudio, ale większość tego, na czym działa, to praca innych: zespołu SharpDevelop, programistów MonoDevelop i Visual Studio for Mac, zespołu ILSpy, Wiesława Šoltésa w przypadku LibreWPF, LibreWinForms i ProGPU, Matta Parkera w przypadku SharpDbg oraz zespołu Roslyn. Każdy projekt ma własną licencję i własnych opiekunów.

W pracy używane są narzędzia programistyczne AI. Rozwój wspiera firma Anthropic w ramach programu Claude for Open Source ([README][readme]), a niektóre commity wymieniają Claude jako współautora, na przykład poprawka w ProGPU, dzięki której obrócone, automatycznie ukrywane karty AvalonDock zaczęły reagować na kliknięcia ([commit][pg-claude]). Taki wiersz pokazuje, że narzędzie pomogło; nie pokazuje, kto napisał każdy wiersz. Narzędzia przyspieszają czytanie nieznanego kodu i wypróbowywanie zmian; kierunek ustalają ludzie, którzy też przeglądają i testują wynik.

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
