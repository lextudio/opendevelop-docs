---
title: 'Bezpłatny dekompilator i debuger .NET dla Windows, macOS i Linux'
description: Otwórz bibliotekę DLL lub pakiet NuGet jako projekt C# tylko do odczytu, poruszaj się po jego typach i debuguj zdekompilowany kod z punktami przerwania. Bezpłatnie i z otwartym kodem źródłowym.
---

# Dekompilowanie i debugowanie biblioteki .NET

Otwórz skompilowaną bibliotekę w OpenDevelop, a stanie się obok Twojego własnego projektu projektem C# tylko do odczytu. Czytasz go w tym samym edytorze, przeszukujesz tymi samymi poleceniami i zatrzymujesz się w nim tym samym debugerem. Dekompilatorem jest silnik [ILSpy](https://github.com/icsharpcode/ILSpy).

![Program zatrzymany w punkcie przerwania w zdekompilowanym kodzie Newtonsoft.Json, z typami po lewej i zmiennymi poniżej](../../features/images/decompiled-debugging.jpg)

Ta strona dotyczy wersji 6.0.0 i nowszych.

## Otwieranie biblioteki DLL jako projektu {#open}

Wybierz polecenie **Plik > Otwórz > Zestaw...** i wskaż plik `.dll`, `.exe` lub pakiet NuGet. Nie potrzebujesz rozwiązania i nie ma czego eksportować ani konfigurować. Zestaw pojawia się w panelu **Projekty**.

Widzisz tam jego przestrzenie nazw, typy i składowe oraz typy bazowe i pochodne każdego typu. Kliknij dwukrotnie jeden z nich, aby otworzyć jego kod.

Kroki opisuje strona [Czytanie zestawu bez jego kodu źródłowego](../manual/assemblies.md).

## Debugowanie kodu, do którego nie masz źródeł {#debug}

Gdy program się zatrzyma, otwórz ramkę biblioteki w oknie **Stos wywołań**. OpenDevelop zdekompiluje bibliotekę i pokaże wykonywaną instrukcję. Od tego momentu działa to tak jak w Twoim własnym kodzie:

- Ustawiaj punkty przerwania w zdekompilowanym pliku. Zostaną trafione ponownie przy następnym uruchomieniu programu.
- Przechodź przez kolejne instrukcje.
- Przeglądaj zmienne lokalne.

Jeśli debuger znajdzie oryginalne symbole i kod źródłowy biblioteki, pokaże je zamiast tego. Jak to zrobić i co zrobić, gdy nie otwiera się żaden kod, opisuje sekcja [Debugowanie kodu bez źródeł](../manual/debugging.md#decompiled-code).

## Korzystaj z reszty środowiska IDE {#in-the-ide}

- **Przejdź do definicji** na typie z biblioteki otwiera jego kod.
- **Znajdź odwołania** przechodzi z Twojego kodu do otwartego zestawu i z powrotem.
- **Analizuj** pokazuje, gdzie używany jest typ lub składowa.
- **Pokaż IL** otwiera kod IL, także z instrukcjami C# pomiędzy instrukcjami IL.
- **Zapisz jako projekt C#...** zapisuje kod do folderu.

Są też wyszukiwanie dekompilatora, tabele metadanych, zasoby i porównywanie dwóch zestawów. Jeśli znasz ILSpy, zobacz [Używanie OpenDevelop zamiast ILSpy](../manual/ilspy.md).

## Warto wiedzieć {#good-to-know}

- Kod powstaje z pliku skompilowanego. Może wyglądać inaczej niż oryginalny kod źródłowy, a zapisany projekt może nie zbudować się bez zmian.
- Duża biblioteka wymaga czasu przy pierwszym debugowaniu. Podstawowa biblioteka .NET zajęła na moim komputerze od 20 do 25 sekund.
- Programy dla .NET Framework można czytać, ale nie debugować.

Wypróbowałem to w systemach macOS i Linux, głównie przez automatyzację środowiska IDE, a programiści wypróbowali debugowanie w Windows. Strony podręcznika mówią, czego nie wypróbowano.

Dalej: [zainstaluj OpenDevelop](../manual/installation.md).
