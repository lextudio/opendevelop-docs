# SharpDevelop, od 2000 do 2019 r.

## Edytor dla wersji zapoznawczej .NET {#an-editor-for-a-preview-of-net}

Mike Krüger rozpoczął SharpDevelop, zapisywany też jako #develop, 11 września 2000 r., wypróbowując pierwszą publiczną wersję zapoznawczą .NET Framework 1.0. Nie było dla niej żadnego dostępnego środowiska IDE, więc Mike napisał edytor, który potrafił uruchamiać kompilator. Już pierwsze wersje miały kolorowanie składni, szablony kodu, eksplorator projektów i konfigurowalne menu narzędzi ([Christoph Wille, „Happy Anniversary”][anniversary], [dziennik zmian][changes]).

Mike napisał później, że projekt opóźnił jego dyplom uniwersytecki o kilka lat. Mniej więcej pół roku po starcie Christoph Wille zaproponował sponsorowanie go i został liderem zespołu ([Mike Krüger, 2008][kruger]). Pierwszy analizator składni C# wniosła Andrea Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, tom 1, rozdział 16; po chińsku).

Dołączyło więcej osób, a projekt prowadzono we współpracy z AlphaSierraPapa, firmą z Leoben w Austrii. Zespół opisał, jak zbudowano program, w książce *Dissecting a C# Application: Inside SharpDevelop* autorstwa Christiana Holma, Mike’a Krügera i Bernharda Spuidy (2003).

Visual Studio .NET ukazało się w lutym 2002 r. Jego pełne edycje były drogie, a nie każdy mógł kupić edycję akademicką, więc było miejsce na bezpłatne środowisko IDE. SharpDevelop opierał się na innych ówczesnych narzędziach z otwartym kodem źródłowym, takich jak NAnt, NUnit i NCover, i po wydaniu Visual Studio nadal cieszył się popularnością w programowaniu sterowanym testami (*.NET 传奇*, tom 1, rozdział 16).

Mike odszedł z projektu w 2005 r., gdy prace od 1.1 do 2.0 były w większości ukończone. Daniel Grunwald, który dołączył do rozwoju mniej więcej w tym czasie ([Mike Krüger, 2008][kruger]), został później kierownikiem technicznym.

## MonoDevelop, osobna linia {#monodevelop-a-separate-line}

Pod koniec 2003 r. Pedro Abelleira zaczął przenosić edytor i silnik uzupełniania na Gtk#, aby mogły działać w Linux. Tak powstał MonoDevelop, który potem utrzymywał Todd Berman ([Miguel de Icaza, 2008][monodevelop]). Oba środowiska IDE rozwijały się osobno; Mike Krüger dołączył do MonoDevelop w kwietniu 2007 r. ([Mike Krüger, 2008][kruger]).

Od 2008 r. MonoDevelop był także środowiskiem IDE dostarczanym z Unity. Xamarin wydał później Xamarin Studio, które łączyło rdzeń MonoDevelop z własnymi dodatkami o zamkniętym kodzie i obsługiwało Windows i OS X, ale nie Linux (*.NET 传奇*, tom 1, rozdział 16). Gdy Microsoft kupił Xamarin, Xamarin Studio stało się Visual Studio for Mac ([Wikipedia][mdwiki]). W Unity 2018.1 instalator dla Mac zawierał Visual Studio for Mac zamiast MonoDevelop ([Jb Evain, 2018][evain]). Visual Studio for Mac wycofano 31 sierpnia 2024 r. (notatka na górze tej samej strony).

Rozwój w repozytorium MonoDevelop Microsoftu w GitHub zakończył się commitem z 29 stycznia 2020 r. ([Lex Li, 2020][mdend]). W 2021 r. pojawiło się już tylko kilka commitów konserwacyjnych, a repozytorium jest zarchiwizowane. Projekt społeczności [dotdevelop][dotdevelop] kontynuuje MonoDevelop od tego ostatniego commita rozwojowego, z interfejsem użytkownika GTK. Jego plan rozwoju z 2023 r. przewidywał przejście z GTK 2 na GTK 3; to zgłoszenie było nadal otwarte w grudniu 2026 r. ([dotdevelop #109][gtk3]).

Istnieją więc dziś dwie osobne linie: dotdevelop kontynuuje MonoDevelop, a [OpenDevelop](opendevelop.md) kontynuuje SharpDevelop. Ich wczesna historia jest wspólna, ale od wielu lat każda rozwija się samodzielnie.

## Wydania {#releases}

Historia git zaczyna się w styczniu 2005 r., gdy kod był w Subversion.

| Wersja | Data | Główne zmiany |
|---|---|---|
| 2.0 | lipiec 2006 | Pokrycie kodu, obsługa Boo, szablony ASP.NET |
| 2.1 | marzec 2007 | Obsługa kilku platform docelowych, FxCop, WiX, zestaw narzędzi zasobów |
| 2.2 | czerwiec 2007 | Lepsze szablony, SharpDevelop Reports 2.2 |
| 3.0 | luty 2009 | Uzupełnianie C# 3.0, F# i IronPython, napisany na nowo debuger, równoległe budowanie |
| 3.1 | wrzesień 2009 | Profiler; projektant Windows Forms dla IronPython |
| 3.2 | maj 2010 | Obsługa IronRuby |
| 4.0 | styczeń 2011 | Nowe środowisko pracy i edytor tekstu, oba w WPF; obsługa .NET 4.0; dodatek Git |
| 4.1 | wrzesień 2011 | NuGet, szablony T4, wizualizatory debugera |
| 4.2 | maj 2012 | Obsługa .NET 4.5, ASP.NET MVC 3, analiza jakości kodu |
| 4.3 | marzec 2013 | Biblioteki przenośne, migracje Entity Framework |
| 4.4 | grudzień 2013 | Obsługa .NET 4.5.1 |
| 5.0 | październik 2014 | Nowy silnik C# oparty na NRefactory 5; tylko C# |
| 5.1 | kwiecień 2016 | Obsługa TypeScript, ulepszenia projektanta WPF |

[Dziennik zmian][changes] wymienia wszystkie wydania.

Liczba commitów w historii git na rok pokazuje, jak aktywny był projekt:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Co z niego wynikło {#what-came-out-of-it}

Kilka części SharpDevelop jest używanych daleko poza nim:

- **AvalonEdit**, edytor tekstu WPF napisany przez zespół SharpDevelop ([repozytorium][avalonedit]), dodano do SharpDevelop w listopadzie 2008 r.
- **ILSpy**, dekompilator .NET, zespół rozpoczął w lutym 2011 r., krótko po ogłoszeniu, że .NET Reflector nie będzie już bezpłatny ([Jeroen Wiert Pluimers, 2011][reflector]). Jego silnik dekompilacji trafił do SharpDevelop w kwietniu 2011 r. Visual Studio 2017 15.6 używało ILSpy do pokazywania zdekompilowanego kodu źródłowego przy przechodzeniu do definicji bez źródeł ([informacje o wydaniu][vs156]). ILSpy 11.0 z 12 sierpnia 2026 r. zastąpił interfejs użytkownika WPF interfejsem w Avalonia, który działa też w Linux i macOS ([informacje o wydaniu][ilspy11]).
- **NRefactory** analizował kod C# w SharpDevelop i w MonoDevelop; pracowali nad nim programiści obu projektów (*.NET 传奇*, tom 1, rozdział 16).

Nie wszystko w środowisku pracy stworzył zespół. **AvalonDock**, bibliotekę dokowania środowiska pracy WPF, stworzył Adolfo Marinucci, a SharpDevelop utrzymywał jej kopię na licencji autora ([licencja][avalondock-license]).

## Licencja {#the-license}

SharpDevelop był początkowo na licencji GPL. 18 grudnia 2005 r. zmieniono ją na LGPL ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)), a 25 stycznia 2014 r. na licencję MIT ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). OpenDevelop także jest na licencji MIT.

## Koniec rozwoju {#the-end-of-development}

Wersja 5.1 z kwietnia 2016 r. była ostatnim wydaniem. We wrześniu 2017 r. Daniel Grunwald [potwierdził][end], że projekt nie jest już rozwijany. Obsługa C# 7 i .NET Core wymagałaby co najmniej dwóch osobolat, zbyt wiele jak na projekt hobbystyczny. W październiku 2019 r. kod źródłowy oznaczono tagiem `v5.1-archival`, a 16 października 2020 r. [repozytorium][repo] zarchiwizowano.

Licencja MIT pozwala każdemu zmieniać i publikować kod, ale nie przynosi ludzi, którzy mają czas go utrzymywać. Części, które miały własnych użytkowników i opiekunów, takie jak ILSpy i AvalonEdit, rozwijały się dalej; środowisko IDE jako całość się zatrzymało.

## Zespół {#the-team}

Plik README ostatniej wersji wymienia:

- Mike Krüger, założyciel
- Daniel Grunwald, kierownik techniczny
- Matt Ward
- Siegfried Pammer
- David Srbecky, debuger
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, zarządzanie projektem
- Bernhard Spuida

Wkład wniosło o wiele więcej osób; pełny zapis znajduje się w [repozytorium][repo]. OpenDevelop zachowuje ich historię w git, a jego licencja zachowuje notę „Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team” ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

[anniversary]: https://web.archive.org/web/2011/http://community.sharpdevelop.net/blogs/christophwille/archive/2010/09/11/happy-anniversary-10-years-of-sharpdevelop.aspx
[changes]: https://github.com/icsharpcode/SharpDevelop/wiki/Release-History
[kruger]: https://mkruegermono.blogspot.com/2008/03/background-story.html
[monodevelop]: https://tirania.org/blog/archive/2008/Mar-14.html
[mdwiki]: https://en.wikipedia.org/wiki/MonoDevelop
[evain]: https://devblogs.microsoft.com/visualstudio/visual-studio-and-unity-2018-1-even-better-together/
[mdend]: https://docs.lextudio.com/blog/the-end-of-monodevelop-80b383dab34b
[dotdevelop]: https://github.com/dotdevelop/dotdevelop
[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[avalonedit]: https://github.com/icsharpcode/AvalonEdit
[reflector]: https://wiert.me/2011/02/06/the-reflector-licensing-debacle/
[vs156]: https://learn.microsoft.com/en-us/visualstudio/releases/2017/vs2017-relnotes-v15.6
[ilspy11]: https://github.com/icsharpcode/ILSpy/releases/tag/v11.0
[avalondock-license]: https://github.com/icsharpcode/SharpDevelop/blob/master/src/Libraries/AvalonDock/License.rtf
[end]: https://github.com/icsharpcode/SharpDevelop/issues/799
[repo]: https://github.com/icsharpcode/SharpDevelop
