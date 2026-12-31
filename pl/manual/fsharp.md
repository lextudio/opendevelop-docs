---
description: F# w OpenDevelop. Uzupełnianie, kolejność plików, odwołania C#, F# Interactive, skrypty, testy i debugowanie oraz to, co nie działa.
---

# Projekty F#

OpenDevelop otwiera, edytuje, buduje, uruchamia i debuguje projekty F#. Obsługa F# jest w zestawie i wymaga tylko zestawu .NET SDK. Ta strona mówi, co działa, a co nie.

| Część | Obsługa |
|---|---|
| Projekty i [szablony](#create-a-project) | Tak |
| [Kolejność plików](#file-order) | Tak, pokazywana i zmieniana w panelu **Projekty** |
| [Uzupełnianie, błędy, nawigacja, zmiana nazwy](#edit-code) | Tak |
| [Odwołania do projektów C#](#use-a-csharp-project) | Tak. Edytor widzi zmiany w kodzie C# po zbudowaniu |
| [Formatowanie](#format-code) | Za pomocą Fantomas, który instalujesz |
| [F# Interactive](#interactive) | Tak |
| [Skrypty (`.fsx`)](#scripts) | Częściowo: edytuje się je jak inne pliki F# i wysyła do F# Interactive. F5 ich nie uruchamia |
| [Testy jednostkowe](#test) | Tak, z Microsoft.Testing.Platform |
| [Debugowanie](#debug) | Tak. Wyrażenia pisze się w C#, z [trzema operatorami F#](#expressions) |
| [Okna WPF](vb-fsharp-desktop.md#events-in-an-f-window) | Tak, z projektantem |
| Projektant Windows Forms | Nie. Napisz formularz w kodzie |
| [Analizatory](#analyzers) z innych pakietów | Nie w edytorze |
| [Dostawcy typów](#type-providers) | Nie wypróbowano z prawdziwym |
| Hot Reload kodu F# | Nie |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Naucz się F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Tworzenie projektu {#create-a-project}

Wybierz **Plik > Nowy > Rozwiązanie** i ustaw pole języka na F#. Lista pochodzi z zestawu .NET SDK. SDK 11 ma następujące szablony dla F#: **Console App**, **Class Library**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** oraz projekty testowe xUnit, NUnit i MSTest. OpenAvalon dodaje [aplikację WPF i Windows Forms](vb-fsharp-desktop.md#templates).

Strona **Kompilacja** opcji projektu ma ustawienia kompilatora F#, zobacz [Budowanie](building.md#project-options).

## Kolejność plików {#file-order}

F# kompiluje pliki projektu w kolejności z pliku projektu. Plik może używać tylko tego, co jest w plikach nad nim.

- Panel **Projekty** wymienia pliki w tej kolejności.
- Aby ją zmienić, kliknij plik prawym przyciskiem myszy i wybierz **Przenieś w górę** lub **Przenieś w dół**. Plik przechodzi obok sąsiada, a jeśli sąsiadem jest folder, obok całego folderu. Plik w folderze w nim pozostaje.
- Aby utworzyć plik, kliknij projekt prawym przyciskiem myszy i wybierz **Dodaj > Nowy element**, a potem **F# Source File (.fs)** lub **F# Script (.fsx)**.
- Nowy plik trafia nad pozostałe pliki swojego folderu. Przenieś go w dół, jeśli potrzebuje któregoś z nich.

Jeśli nazwa z innego pliku jest „not defined”, najpierw sprawdź kolejność. Edytor uwzględnia nową kolejność bez ponownego uruchamiania.

## Edytowanie kodu {#edit-code}

| Działa | Uwagi |
|---|---|
| Uzupełnianie i pomoc dotycząca parametrów | Także dla typów z projektów C# i pakietów. Na liście, która otworzyła się sama, Spacja i Enter niczego nie przyjmują, dopóki nie wpiszesz litery; Tab przyjmuje |
| Błędy i ostrzeżenia podczas pisania | |
| Informacje po najechaniu | Typ, dokumentacja i zestaw nazwy |
| Przejście do definicji, typu lub implementacji | Także do FSharp.Core |
| Znajdź odwołania, podświetlanie, zmiana nazwy | We wszystkich plikach projektu F# |
| Wywołujący funkcję | |
| Typy w wierszu, takie jak `: float` po nazwie | [Śródwierszowe podpowiedzi](editor.md#hints-while-you-read) |
| Zwijanie oraz wyblakły kod pomijany przez `#if` | |
| Nieużywane wiersze `open` i nieużywane nazwy na szaro | |
| Żarówka | Dodaje wiersz `open` dla nieznanej nazwy, na przykład `open System.Text` dla `StringBuilder`, lub zastępuje nazwę podobną. Dodaje brakujące przypadki `match`, brakujące pola rekordu i składowe interfejsu. Usuwa niepotrzebne nawiasy |
| Enter | Po wierszu kończącym się na `=`, `->`, `then`, `do` lub nawiasie otwierającym następny wiersz zaczyna się o krok dalej w prawo |

**Znajdź symbole bazowe** i **Znajdź symbole pochodne** nie działają.

Wiedza edytora o F# pochodzi z serwera językowego FsAutoComplete, który OpenDevelop zawiera. Nie uruchamia się on, gdy folder jest w [trybie ograniczonym](workspace-trust.md).

## Korzystanie z projektu C# {#use-a-csharp-project}

Projekt F# może odwoływać się do projektu C#. W pliku F# uzupełnianie, informacje po najechaniu, pomoc dotycząca parametrów i błędy znają typy C#. **Przejdź do definicji** na takim typie lub składowej otwiera plik C# z Twojego rozwiązania i tak samo jest dla projektu Visual Basic. **Wkrocz** przechodzi z F# także do pliku C#.

**Zbuduj po zmianie kodu C#.** Edytor odczytuje zbudowaną bibliotekę projektu C#. Nowa metoda C# jest w pliku F# „not defined”, dopóki nie zbudujesz.

## Formatowanie kodu {#format-code}

**Edycja > Format > Przeformatuj** (Ctrl+K, Ctrl+D) wymaga [Fantomas](https://fsprojects.github.io/fantomas/), programu formatującego F#. Bez niego nic się nie zmienia, a komunikat proponuje jego instalację. Możesz też zainstalować go samodzielnie dla rozwiązania, w folderze rozwiązania:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Aby mieć go w każdym rozwiązaniu, użyj zamiast tego `dotnet tool install --global fantomas`. Wypróbowałem pierwszy sposób, ale nie drugi ani przyciski komunikatu.

## F# Interactive {#interactive}

**Widok > F# Interactive** otwiera `dotnet fsi` w panelu **Terminal**. Zaznacz kod w pliku F# i naciśnij Alt+Enter, aby go tam uruchomić. Szczegóły opisuje strona [C# Interactive i F# Interactive](interactive.md).

F# Interactive nie zna Twojego projektu. Najpierw załaduj to, czego potrzebujesz:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Skrypty {#scripts}

Plik `.fsx` ma uzupełnianie, informacje po najechaniu i oznaczenia błędów, także poza projektem, a Alt+Enter wysyła jego wiersze do F# Interactive. F5 go nie uruchamia: panel **Lista błędów** informuje, że pojedyncze pliki nie są obsługiwane. Aby uruchomić cały skrypt, użyj panelu **Terminal**:

```bash
dotnet fsi script.fsx
```

W skrypcie nie można zatrzymać się w punkcie przerwania. W tym celu umieść kod w projekcie konsolowym. C# ma tu więcej: zobacz [aplikacje C# oparte na pliku](projects.md#file-based-apps).

## Testowanie {#test}

Panel **Testy jednostkowe** działa z F# tak jak z C#, jeśli projekt testowy używa [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform). Dla nowego projektu wybierz **xUnit Test Project**, a w jego opcjach xUnit **v3**. Testy to funkcje modułu lub składowe klasy, a panel pokazuje nazwy takie jak ta, tak jak je zapisano:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Nadaj modułowi inną nazwę niż projektowi. Z xUnit v3 moduł `Tests` w projekcie `Tests` zatrzymuje budowanie błędem FS0247.

## Debugowanie {#debug}

[Debugowanie](debugging.md) działa jak w C#: punkty przerwania, punkty przerwania funkcji, komunikaty dziennika, kroki, stos wywołań, zmienianie zmiennej i wyjątki. Zmienne lokalne pokazują wartości F# tak, jak zapisuje je F#, na przykład:

| Wartość | Pokazywana jako |
|---|---|
| Rekord | `{ Name = "Ada" Age = 36 }`, z polami poniżej |
| Przypadek unii | `Circle 1.0` |
| Opcja | `Some(Circle 1.0)` |
| Lista | `Length = 2` |

Po wyjściu z funkcji widać też zwróconą przez nią wartość.

### Pisz wyrażenia w C# {#expressions}

**Śledzenie**, **Szybki podgląd**, **Konsola** i warunki punktów przerwania czytają C#, a nie F#. Trzy operatory są operatorami F#, gdy program jest wstrzymany w kodzie F#:

| Operator | Znaczenie |
|---|---|
| `n = 2` | Porównuje, jak w F#. `n == 2` też działa |
| `n <> 2` | Różne. `n != 2` też działa |
| `n <- 2` | Nadaje `n` wartość 2 |

Wszystko inne pisz w C#:

| Zamiast F# | Napisz |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` lub <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Inne ograniczenia {#debug-limits}

- W bloku `async` widać tylko wartości, których reszta bloku jeszcze używa. W bloku `task` poszukaj pod `this` w **Zmiennych lokalnych** lub wpisz nazwę w **Śledzeniu**.
- Wartości na końcu każdego wiersza, które C# ma, gdy program jest wstrzymany, w F# nie ma.

## Analizatory {#analyzers}

Edytor oznacza niepotrzebne nawiasy i kod pomijany przez `#if`. Nie wczytuje analizatorów F# z pakietów, takich jak te tworzone z zestawem FSharp.Analyzers SDK, i nie ma opcji włączania większej liczby własnych sprawdzeń. Nadal można uruchomić narzędzie `fsharp-analyzers` w panelu **Terminal** lub podczas budowania; nie wypróbowałem tego.

## Dostawcy typów {#type-providers}

Zarówno kompilator, jak i serwer językowy wczytują dostawcę typów, do którego odwołuje się projekt. Nie wypróbowałem prawdziwego, takiego jak FSharp.Data, więc nie potrafię powiedzieć, jak dobrze działa z nim uzupełnianie. Dostawca typów wykonuje kod pakietu podczas edycji. Otwieraj taki projekt tylko, jeśli mu [ufasz](workspace-trust.md).

## Co wypróbowano {#what-was-tried}

W systemie macOS z procesorem Apple silicon i .NET SDK 11, z serwerem językowym i debugerem testowej wersji 6.0.0, ale poza oknem środowiska IDE: wszystkie części tej strony dotyczące edycji, projektu C#, formatowania, debugowania i wyrażeń, z aplikacją konsolową z trzech plików i biblioteką C#, oraz uruchomienie projektu testowego xUnit v3. Własne testy projektu obejmują kolejność plików, nazwy testów, drogę z F# do plików C# i Visual Basic, klawisze przyjmujące pozycję listy uzupełniania i wysyłanie kodu do F# Interactive z .NET 10 i 11.

W oknie środowiska IDE w Ubuntu, klawiaturą i myszą: uzupełnianie, informacje po najechaniu, wskazówki i oznaczenia błędów w projekcie i skrypcie, wiersz `open` z żarówki, **Przejdź do definicji** w F# i do pliku C#, znajdowanie odwołań, zmiana nazwy, przenoszenie pliku, komunikat o Fantomas, wysłanie wiersza do F# Interactive, punkt przerwania, zmienne lokalne, porównania w **Śledzeniu**, wkraczanie do C# oraz uruchomienie testów xUnit v3, także z debugerem. Pozostałe pozycje żarówki, pliki z **Dodaj > Nowy element**, szare nazwy, dodatkowy krok po Enter i `<-` są nowsze niż uruchomienie w macOS i nie wypróbowano ich w oknie. Dwa ostatnie obejmują testy.
