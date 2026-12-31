---
title: 'Bezpłatny debuger C# i .NET z otwartym kodem źródłowym w środowisku IDE'
description: Debuguj programy .NET w systemach Windows, macOS i Linux z warunkowymi punktami przerwania, komunikatami dziennika, dołączaniem do procesu, zdekompilowanym kodem i kilkoma programami naraz.
---

# Debugowanie programów .NET

OpenDevelop debuguje programy .NET w systemach Windows, macOS i Linux. Jego debugerem jest [SharpDbg](https://github.com/MattParkerDev/sharpdbg), projekt z otwartym kodem źródłowym autorstwa Matta Parkera, napisany w C#. OpenDevelop używa [rozwidlenia](https://github.com/lextudio/sharpdbg) z własnymi zmianami.

![Program zatrzymany w punkcie przerwania wraz ze zmiennymi](../../manual/images/debugging.png)

## Co możesz zrobić {#what-you-can-do}

- Zatrzymać się w wierszu, tylko pod warunkiem lub po określonej liczbie trafień. Punkt przerwania może też zapisać komunikat i się nie zatrzymywać.
- Wykonywać kroki, uruchamiać do kursora i ustawiać następną instrukcję do wykonania.
- Przeglądać zmienne, śledzone wyrażenia, stos wywołań i wątki oraz obliczać wyrażenia.
- Dołączać do już działającego programu .NET.
- Otwierać zdekompilowany kod źródłowy, gdy biblioteka nie ma symboli.
- Uruchamiać z profilami z pliku `launchSettings.json`.

## Znajdź właściwe narzędzie {#jobs}

| Chcesz | Użyj |
|---|---|
| Widzieć wartości podczas czytania kodu | Gdy program jest wstrzymany, pojawiają się po wierszach, które ich używają, a zmieniona wartość ma inny kolor |
| Zatrzymywać się tylko wtedy, gdy ma to znaczenie | Punkt przerwania z warunkiem, liczbą trafień albo czekający na inny punkt przerwania |
| Zajrzeć do biblioteki bez jej kodu źródłowego | [Zdekompilowany kod](decompiler.md) z punktami przerwania |
| Śledzić program, który już działa | **Debugowanie > Dołącz do procesu** |
| Debugować klienta i jego serwer | [Kilka projektów startowych](../manual/several-projects.md) |
| Dowiedzieć się, dlaczego program uległ awarii | **Debugowanie > Debuguj zrzut pamięci** |
| Debugować jeden plik | [Pliki C# bez projektu](csharp-scripts.md) |
| Debugować na telefonie | [Aplikacje na Androida i iOS](mobile.md) |

Pierwsze dwie pozycje, zrzut pamięci i zdekompilowany kod wymagają wersji 6.0.0 lub nowszej.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Nowości w 6.0.0 {#new-in-6-0-0}

Większość z nich wypróbowałem na testowych wersjach 6.0.0 w systemie macOS. Co działało, a co nie, opisuje sekcja [Debugowanie](../manual/debugging.md#more-debugger-windows). W systemie Linux sprawdzono tylko podstawowe debugowanie.

- Debugowanie kilku programów naraz, na przykład [kilku projektów startowych](../manual/several-projects.md).
- Zatrzymywanie w kodzie strony Blazor WebAssembly w przeglądarce opartej na Chromium.
- Debugowanie usług aplikacji [Aspire](../manual/aspire.md) za pomocą dodatku Aspire.

- Więcej okien debugera: Automatyczne, Zadania, Stosy równoległe, Równoległy podgląd wyrażeń, Pamięć, Rejestry, Dezasemblacja, Szybki podgląd i Eksplorator śladu stosu.
- Drzewo wizualne na żywo działającego programu WPF.
- Zmienianie wartości podczas debugowania w oknach zmiennych i w etykietce narzędzia.
- Punkty przerwania funkcji, tymczasowe i zależne, grupy punktów przerwania, punkty migawki, Wkrocz do określonego wywołania, Run to Click i Wymuś uruchomienie do kursora.
- Ponowne dołączanie do ostatniego programu poleceniem Ponownie dołącz do procesu.
- Karta wyjątku pod wierszem, PerfTips, przypięte etykietki danych oraz wizualizatory dla JSON i obrazów.
- Oryginalne symbole i kod źródłowy biblioteki, przed dekompilatorem.
- Otwieranie zrzutu pamięci poleceniem **Debugowanie > Debuguj zrzut pamięci**.
- [Debugowanie kodu bez źródeł](../manual/debugging.md#decompiled-code): ustawianie punktów przerwania i krokowanie w zdekompilowanej bibliotece.

Polecenia i skróty opisuje strona [Debugowanie](../manual/debugging.md) w podręczniku.

## Nieobsługiwane {#not-supported}

Programy dla .NET Framework.
