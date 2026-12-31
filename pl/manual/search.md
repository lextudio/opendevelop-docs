# Wyszukiwanie

**Szukaj > Znajdź...** (Ctrl+Shift+F) otwiera okno **Znajdź w plikach**. Przeszukuje tekst w plikach Twojego rozwiązania i pokazuje dopasowania w panelu **Wyniki wyszukiwania**. O zmianie nazwy symbolu zobacz [Edytowanie kodu](editor.md).

Te kroki wypróbowano w systemie macOS z przykładem TipCalculator ze strony [Twój pierwszy program OpenAvalon](../ui-framework/first-program.md). Okno i opcje wypróbowano ponownie w testowej wersji 6.0.0, jak zaznaczono niżej; wcześniejsze testy wykonano w 5.9.8.

## Okno Znajdź w plikach {#the-find-in-files-window}

![Okno Znajdź w plikach](../../manual/images/find-in-files.png)

| Pole | Działanie |
|---|---|
| **Find what** | Tekst do znalezienia. Lista pamięta wcześniejsze wyszukiwania. |
| **Look in** | Gdzie szukać: **bieżący dokument**, **bieżące zaznaczenie**, **wszystkie otwarte dokumenty**, **cały projekt** lub **całe rozwiązanie**. |
| **File types** | Wzorzec nazw plików, na początku `*.*`. |
| **Uwzględnij wielkość liter** | Odróżnia `Percent` od `percent`. Bez tego pasują oba. |
| **Całe wyrazy** | Znajduje tekst tylko jako cały wyraz. |
| **Używaj wyrażeń regularnych** | Odczytuje tekst jako wyrażenie regularne. |

**Znajdź wszystkie** uruchamia wyszukiwanie i wymienia każde dopasowanie. **Znajdź następny** nie jest dostępne, dopóki nie wpiszesz tekstu. W 6.0 wpisałem `Percent` i nacisnąłem **Znajdź następny** trzy razy. Za każdym razem edytor zaznaczył następne dopasowanie, bez opcji Uwzględnij wielkość liter: `percent` w wierszu 8, `Percent` w wierszu 18 i `percent` w wierszu 20 pliku `Tip.cs`. Okno pozostawało przy tym otwarte. Po zamknięciu okna wysłałem raz F3 z narzędzia testowego; zaznaczenie się nie przesunęło, ale narzędzie może nie wysyłać klawisza tak jak klawiatura, więc F3 i **Szukaj > Znajdź następny** nie są potwierdzone.

Nazwy w **Look in** pochodzą ze źródeł OpenDevelop; okno pokazywało pięć pozycji i wypróbowano wyszukiwanie w całym rozwiązaniu. Opcje wypróbowano poleceniem testowym, które wykonuje to samo wyszukiwanie w otwartych plikach, z kopią przykładu, która miała plik `Words.cs` z pierwszym wierszem `// Percent percent PERCENT PercentX xPercent`:

- Bez **Uwzględnij wielkość liter** wyszukiwanie `Percent` znalazło wszystkie zapisy, w tym `PercentX` i `xPercent`. Z tą opcją tylko dokładny zapis.
- **Całe wyrazy** pominęło `PercentX` i `xPercent`. Gdy włączone było też **Uwzględnij wielkość liter**, znaleziono tylko dokładny cały wyraz.
- Z opcją **Używaj wyrażeń regularnych** wzorzec `a.b` znalazł `a.b`, `a1b` i `a+b`. Bez niej tylko `a.b`. Wzorzec z brakującym nawiasem, `(`, dał błąd „Invalid pattern '(' at offset 1. Not enough )'s.” i żadnych wyników.
- **File types**: w 5.9.8 to pole nie miało w teście żadnego efektu. W 6.0 to samo polecenie testowe, uruchomione dla całego rozwiązania i dla otwartych plików, znalazło dopasowania w plikach `.cs` i `.xaml` przy `*.*` oraz `*.cs;*.xaml`, tylko w plikach `.cs` przy `*.cs`, tylko w plikach `.xaml` przy `*.xaml` i nic przy `*.txt`. Następnie wpisałem te same wzorce w pole **File types** samego okna i nacisnąłem **Znajdź wszystkie**. Panel Wyniki wyszukiwania pokazał 6 dopasowań dla `*.cs`, 2 dla `*.xaml`, 8 dla `*.cs;*.xaml` i żadnego dla `*.txt`.


## Panel Wyniki wyszukiwania {#the-search-results-pad}

Naciśnij **Znajdź wszystkie**, a panel **Wyniki wyszukiwania** otworzy się na dole okna.

![Panel Wyniki wyszukiwania z dopasowaniami Percent](../../manual/images/search-results.png)

Górny wiersz mówi, co przeszukano i ile jest dopasowań w ilu plikach, na przykład „Occurrences of 'Percent' (8 occurrences in 2 files)”. Każde dopasowanie to wiersz z numerem wiersza i kolumny w nawiasach, tekstem wiersza z pogrubionym dopasowaniem i plikiem. Bez **Uwzględnij wielkość liter** wyszukiwanie `Percent` znalazło też `percent`.

Pozycja **Narzędzia** menu Okna wymienia panel Wyniki wyszukiwania (w tej wersji nie wypróbowano). Dwa przyciski ze strzałką na końcu paska narzędzi panelu rozwijają i zwijają wszystkie grupy. Dwóch przycisków z ikoną wyszukiwania na początku nie wypróbowano.

## Zamienianie {#replace}

**Szukaj > Zamień...** (Ctrl+H) to to samo okno do zmieniania tekstu. Wypróbowałem zamianę poleceniem testowym, które wykonuje tę samą pracę na tekście otwartego edytora i nie zapisuje pliku:

- Wyrażenie regularne z grupą, `foo\((\d+)\)` zamieniane na `bar[$1]`, zmieniło `foo(1)` na `bar[1]`, a `foo(22)` na `bar[22]`.
- Z opcjami **Uwzględnij wielkość liter** i **Całe wyrazy** zamiana `Percent` na `Q` zmieniła tylko jedno samodzielne `Percent`, a nie `percent`, `PERCENT`, `PercentX` ani `xPercent`.

Samego okna, z przyciskami **Zamień** i **Zamień wszystkie**, nie otwarto na potrzeby tej strony.
