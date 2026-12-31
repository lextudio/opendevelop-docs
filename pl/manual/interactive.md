# C# Interactive i F# Interactive

Okno interaktywne wykonuje kod w miarę wpisywania, bez projektu. Użyj go, aby wypróbować wyrażenie lub kilka wierszy z pliku. OpenDevelop ma **C# Interactive** i **F# Interactive**, oba w panelu [**Terminal**](terminal.md).

Oba są częścią OpenDevelop od 6.0.0. Starsze wersje nie mają C# Interactive, a ich F# Interactive wymaga `fsi.exe` z .NET Framework, więc nie działa w macOS i Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Wypróbuj C# od razu](walkthroughs/csharp-interactive.md), [Naucz się F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Otwieranie {#open}

Wybierz **Widok > C# Interactive** lub **Widok > F# Interactive**. Działa z zestawem .NET SDK wybranym w **Narzędzia > Opcje > .NET SDK**, zobacz [Zestawy .NET SDK](dotnet-sdks.md). Pracuje w folderze otwartego rozwiązania lub w otwartym folderze.

To wykonuje kod, więc nie uruchamia się, gdy folder jest w trybie ograniczonym. Zobacz [Zaufanie obszaru roboczego](workspace-trust.md).

## Wpisywanie kodu {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- W C# pomiń ostatni średnik, aby zobaczyć wartość wyrażenia. Wiersz ze średnikiem nic nie pokazuje.
- To, co zdefiniujesz, jest dostępne w kolejnych wpisach.
- Niedokończony wpis jest kontynuowany w następnym wierszu, który zaczyna się od kropki. Wykonuje się, gdy jest kompletny.
- C# Interactive zna przestrzenie nazw nowego projektu konsolowego, więc `List<int>` lub `File` nie wymagają `using`.
- W F# zakończ wpis za pomocą `;;`.

## Wysyłanie kodu z edytora {#send-code}

Zaznacz kod w pliku C# lub F# i naciśnij **Alt+Enter** albo wybierz **Wyślij do C# Interactive** lub **Wyślij do F# Interactive** w menu kontekstowym edytora lub w menu **Edycja**. Na komputerze Mac Alt to klawisz Option.

Bez zaznaczenia OpenDevelop wysyła wiersz z kursorem i przenosi kursor do następnego wiersza, więc można naciskać klawisz wielokrotnie, przechodząc przez plik. Okno otwiera się, jeśli nie jest jeszcze otwarte, a klawiatura zostaje w edytorze. W przypadku F# OpenDevelop dodaje `;;`.

C# Interactive nie zna Twojego projektu: nie ma odwołań do typów projektu ani jego pakietów.

## Polecenia C# Interactive {#commands}

| Polecenie lub klawisz | Działanie |
|---|---|
| `#help` | Wymienia polecenia oraz pokazuje folder i wersję .NET |
| `#reset` | Zapomina wszystko i zaczyna od nowa |
| `#clear` | Czyści ekran |
| `#r "path.dll"` | Dodaje odwołanie |
| `#load "file.csx"` | Wykonuje plik w oknie |
| `#exit` | Kończy je |
| Tab | Uzupełnia nazwę |
| Alt+strzałka w górę, Alt+strzałka w dół | Wcześniejsze i późniejsze wpisy |
| Ctrl+C | Zatrzymuje wykonywany kod |

Jeśli kod nie zatrzyma się w ciągu dwóch sekund po Ctrl+C, C# Interactive uruchamia się ponownie, a jego zmienne zostają utracone. Tak działa pętla nieskończona.

F# Interactive to `dotnet fsi` z zestawu SDK. `#help;;` wymienia jego polecenia, a `#quit;;` je kończy. Wyślij kod ponownie, aby uruchomić nowe.

Aby zatrzymywać się w punktach przerwania, debuguj plik: zobacz [aplikacje C# oparte na pliku](projects.md#file-based-apps).

## Co wypróbowałem {#what-i-tried}

W systemie macOS z procesorem Apple silicon i .NET SDK 11, z testową wersją 6.0.0: oba okna, Alt+Enter wiersz po wierszu w obu językach, błąd C# i wyjątek, `#help`, Ctrl+C w pętli nieskończonej oraz ponowne uruchomienie F# Interactive po `#quit;;`. Nie wypróbowałem `#r`, `#load`, `#reset`, uzupełniania ani Windows i Linux.
