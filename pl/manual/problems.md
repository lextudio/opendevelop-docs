# Błędy i zadania

Dwa panele wymieniają problemy i niedokończoną pracę w kodzie: **Lista błędów** to, co znalazł kompilator, a **Lista zadań** komentarze takie jak `TODO`. O samym budowaniu zobacz [Budowanie](building.md).

Te kroki wypróbowano w systemie macOS w OpenDevelop 5.9.8 z przykładem TipCalculator ze strony [Twój pierwszy program OpenAvalon](../ui-framework/first-program.md). Tam, gdzie tekst mówi 6.0, wypróbowałem je ponownie w testowej wersji 6.0.0.

## Lista błędów {#error-list}

![Panel Lista błędów z trzema przyciskami](../../manual/images/error-list-pad.png)

Panel ma u góry trzy przyciski. Każdy pokazuje liczbę pozycji: **Błędy**, **Ostrzeżenia** i **Komunikaty**. Tabela pod nimi ma kolumny `!` (rodzaj pozycji), **Wiersz**, **Opis**, **Plik** i **Ścieżka**.

Dwie listy rozwijane zawężają listę:

| Lista rozwijana | Możliwości |
|---|---|
| **Zakres** | Całe rozwiązanie, Otwarte dokumenty, Bieżący projekt, Bieżący dokument |
| **Źródło** | Kompilacja + analiza na żywo, Tylko kompilacja, Tylko analiza na żywo |

Pozycje kompilacji pochodzą z ostatniego budowania. Pozycje analizy na żywo pochodzą z usługi językowej w trakcie pisania. Błąd zgłaszany przez obie jest wymieniony raz. W 6.0 sprawdziłem filtr przez automatyzację środowiska IDE z jednym błędem budowania, a nie przez wybieranie z list rozwijanych.

Wpisałem błędny wiersz do `Tip.cs`:

```csharp
int broken = "text";
```

Edytor podkreśla go na czerwono w trakcie pisania. Po zbudowaniu panel pokazał w 6.0 „1 Errors, 0 Warnings, 0 Messages” i jeden wiersz: „Cannot implicitly convert type 'string' to 'int' (CS0029)” z numerem wiersza i kolumny. W 5.9.8 ten sam błąd był wymieniony dwa razy, ponieważ `dotnet build` wypisuje każdą diagnostykę ponownie w końcowym podsumowaniu, a środowisko IDE odczytywało oba wiersze; 6.0 wymienia go raz. W pierwszej próbie użyto projektu przeznaczonego dla Windows w macOS; tam budowanie zatrzymało się wcześnie z ostrzeżeniem NETSDK1100 i dodałem do projektu `<EnableWindowsTargeting>true</EnableWindowsTargeting>`, aby dotrzeć do kompilatora.

Otwórz panel poleceniem **Widok > Lista błędów**. Dwukrotne kliknięcie pozycji przechodzi do kodu, jak w [Budowaniu](building.md#errors-and-output). W 6.0 dwukrotne kliknięcie powyższego błędu otworzyło `Tip.cs` z kursorem w wierszu 7, kolumnie 18; pierwsze kliknięcie tylko zaznaczyło wiersz. W Liście zadań też to działało, jak pokazano niżej.

## Lista zadań {#task-list}

![Panel Lista zadań z TODO i HACK](../../manual/images/task-list.png)

Panel **Lista zadań** zbiera komentarze zaczynające się od znacznika. Wpisałem te dwa wiersze do `Tip.cs`:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

Panel wymienił oba wraz z ich wierszem (7 i 8), tekstem i plikiem. Kolumny to `!`, **Wiersz**, **Opis**, **Plik** i **Ścieżka**. Dwukrotne kliknięcie wiersza `TODO` umieściło kursor w wierszu 7, kolumnie 5, w edytorze.

### Znaczniki {#tags}

Dla każdego znacznika jest jeden przycisk u góry panelu: `TODO`, `HACK`, `FIXME`, `UNDONE` i `NOTE`. Wciśnięty przycisk pokazuje komentarze z tym znacznikiem. Gdy `TODO` było wyłączone, lista zachowała tylko pozycję `HACK`. **Narzędzia > Opcje** ma stronę **Lista zadań** dla samych znaczników; zobacz [Opcje](options.md). Strona ta wymienia pięć znaczników na **Liście tokenów**, z polem **Nazwa** i przyciskami **Dodaj**, **Zmień** i **Usuń**. Aby dodać własny znacznik, wpisz go w polu i naciśnij **Dodaj**. W 6.0 dodałem `MYTAG`, a komentarz `// MYTAG: three` pojawił się w panelu. Dodałem go przez automatyzację środowiska IDE i nie uruchomiłem środowiska IDE ponownie, aby sprawdzić, czy zostaje.

### Które komentarze są znajdowane {#which-comments-are-found}

W 6.0 wypróbowałem te komentarze w pliku C#, w pliku z rozszerzeniem `.vb`, w pliku z rozszerzeniem `.txt` i w pliku XAML. Panel był ustawiony na bieżący plik:

| Komentarz | Wymieniony |
|---|---|
| `// TODO: text` i `//TODO no space` | Tak |
| `int a; // TODO: text` po kodzie | Tak |
| `//   TODO: text` z kilkoma spacjami | Tak |
| `// TODO` bez tekstu | Tak, z tekstem `TODO` |
| `var u = "http://x"; // TODO: y` | Tak |
| `// todo: text` małymi literami | Nie |
| `/* TODO: text */` | Nie |
| `/// <summary>TODO: text</summary>` | Nie |
| `// not a TODO: text`, ze znacznikiem w środku | Nie |
| `"TODO: text"` w ciągu znaków | Nie |
| `<!-- TODO: text -->` w XAML | Nie |
| `' TODO: text` i `REM TODO: text` w Visual Basic | Tak |
| `' HACK: text` w Visual Basic | Tak |
| `// TODO: text` w pliku `.txt` | Tak |

Znacznik musi więc rozpoczynać komentarz i być zapisany wielkimi literami. W 5.9.8 komentarze Visual Basic nie były znajdowane, a wiersz z `//` w ciągu przed komentarzem nie był wymieniany; w 6.0 oba działają. Tabulatora przed znacznikiem nie wypróbowano ponownie.

### Lista nie nadąża za każdą edycją {#the-list-does-not-follow-every-edit}

Gdy wpisałem `// TODO: live` i końcowy Enter do pliku, pozycja pojawiła się od razu. Gdy potem cofnąłem pisanie, pozycja została na liście, a jej tekst był błędny: pokazywała `TODO: liveusing System.ComponentModel;`, co łączy stary komentarz z następnym wierszem. Zniknęła po ponownym przeskanowaniu plików, co zrobiłem poleceniem testowym. W 5.9.8 plik był skanowany ponownie po otwarciu, po naciśnięciu w nim Enter i w kilku innych przypadkach; nie sprawdziłem, które inne przypadki nadal się liczą w 6.0. Zapisywania pliku tym razem nie wypróbowano. Jeśli pozycja jest nieaktualna, otwórz plik ponownie. W 5.9.8 działało też naciśnięcie Enter w pliku.

### Zakres {#scope}

Pole po lewej stronie przycisków mówi, gdzie panel szuka. Pokazywało **Rozwiązanie**. Panel zna następujące zakresy: rozwiązanie, projekt, wszystkie otwarte pliki, bieżący plik, przestrzeń nazw i bieżącą klasę. Ustawienie zakresu na bieżący plik zachowało obie pozycje, ponieważ oba komentarze są w otwartym pliku. Ustawiłem go poleceniem testowym. Otwarcie listy kliknięciem i wybranie pozycji nie zmieniło w moim teście zakresu, więc nie potrafię powiedzieć, jak zachowuje się z myszą.
