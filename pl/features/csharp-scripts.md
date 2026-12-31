---
title: 'Uruchamianie i debugowanie pojedynczego pliku C# bez projektu'
description: Otwórz jeden plik .cs, naciśnij F5, a uruchomi się z punktami przerwania. Projekt nie jest potrzebny. Z oknami C# Interactive i F# Interactive, w systemach Windows, macOS i Linux.
---

# Pliki C# bez projektu

Do małego narzędzia lub szybkiego testu nie potrzebujesz rozwiązania ani projektu. Otwórz jeden plik `.cs` w OpenDevelop i naciśnij F5. Program się uruchomi i zatrzyma w Twoich punktach przerwania.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Ta strona dotyczy wersji 6.0.0 i nowszych.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [C# w jednym pliku](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Uruchamianie i debugowanie pliku {#run}

Otwórz folder pliku, a potem plik.

| Aby to zrobić | Naciśnij |
|---|---|
| Debugować plik z punktami przerwania i zmiennymi | F5 |
| Uruchomić go w panelu **Terminal** | Ctrl+F5 (Alt+F5 w systemie macOS) |

Plik musi mieć instrukcje najwyższego poziomu lub statyczną metodę `Main`, a w jego folderze ani w folderze nadrzędnym nie może być projektu C#. Uruchamia się tak, jak `dotnet run` uruchamia plik, więc potrzebujesz zestawu .NET SDK 10 lub nowszego.

### Przekazywanie argumentów {#arguments}

Wybierz polecenie **Debugowanie > Ustawienia uruchamiania aplikacji opartej na pliku**. OpenDevelop zapisze obok programu plik, na przykład `hello.run.json` dla `hello.cs`, i go otworzy. Wpisz argumenty w `commandLineArgs`. Używają ich zarówno F5, jak i Ctrl+F5, a także `dotnet run`.

### Bez folderu {#no-folder}

Bez otwartego folderu lub gdy otwarte jest rozwiązanie, kliknij prawym przyciskiem myszy w edytorze i wybierz **Debuguj aplikację opartą na pliku** albo **Uruchom aplikację opartą na pliku**.

## Wypróbuj kilka wierszy {#interactive}

**Widok > C# Interactive** i **Widok > F# Interactive** otwierają okno, które wykonuje kod w miarę wpisywania. Możesz też pozostać w swoim pliku: naciśnij **Alt+Enter**, a wiersz z kursorem wykona się w oknie. Naciśnij ponownie, aby wykonać następny wiersz.

```text
> var a = 20;
> a + 1
21
```

Polecenia opisuje strona [C# Interactive i F# Interactive](../manual/interactive.md).

## Którego użyć {#choose}

| Chcesz | Użyj |
|---|---|
| Wypróbować wyrażenie lub kilka wierszy | C# Interactive lub F# Interactive |
| Napisać mały program i zatrzymywać się w punktach przerwania | Jeden plik `.cs` i F5 |
| Pracować z kilkoma plikami, testami lub interfejsem użytkownika | [Projekt](../manual/first-project.md) |

Gdy plik przestaje wystarczać, wybierz polecenie **Buduj > Konwertuj aplikację opartą na pliku na projekt**. OpenDevelop zapisze projekt w folderze obok pliku i zachowa plik.

## Warto wiedzieć {#good-to-know}

- C# Interactive nie zna Twojego projektu ani jego pakietów.
- F# ma okno interaktywne, ale pojedynczy plik F# nie uruchamia się klawiszem F5.
- Wypróbowałem powyższy program z punktem przerwania i argumentem oraz oba okna interaktywne w systemie macOS z procesorem Apple silicon, przez automatyzację środowiska IDE. Nie wypróbowałem systemów Windows i Linux.

Szczegóły opisuje sekcja [Aplikacje C# oparte na pliku](../manual/projects.md#file-based-apps) w podręczniku. Dalej: [zainstaluj OpenDevelop](../manual/installation.md).
