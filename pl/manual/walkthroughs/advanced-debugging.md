<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Zaawansowane debugowanie

Warunki, punkty rejestrowania, wyjątki, wątki, Hot Reload i nie tylko.

To jest przewodnik **Zaawansowane debugowanie** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Przygotuj program {#prepare}

Utwórz program konsolowy w C# i zastąp tekst pliku Program.cs tymi wierszami:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Zatrzymuj się tylko wtedy, gdy to ważne {#condition}

Kliknij margines po lewej stronie wiersza z total += Square(i), aby ustawić punkt przerwania, a potem kliknij go prawym przyciskiem myszy. Wybierz „Warunkowy”, wpisz i == 50 i naciśnij F5. Program zatrzyma się tylko w 50. obiegu.

## 3. Sprawdzaj i zmieniaj wartości {#inspect}

Ustaw kursor na total i naciśnij Shift+F9. „Szybki podgląd” pokazuje wartość, a także oblicza wyrażenia takie jak total / i. W panelu „Zmienne lokalne” (Widok > Debugowanie > Zmienne lokalne) możesz nadać i inną wartość; program będzie działał dalej z nią.

## 4. Przechodź tam, gdzie chcesz {#step}

F11 wchodzi do Square, Shift+F11 wychodzi z niej, F10 przechodzi przez wywołanie bez wchodzenia. Kliknij wiersz prawym przyciskiem myszy i wybierz „Uruchom do kursora”, aby od razu tam przejść, albo „Ustaw bieżącą instrukcję”, aby kontynuować od tego miejsca bez wykonywania wierszy pomiędzy.

## 5. Zapisuj w wynikach zamiast się zatrzymywać {#log}

Kliknij punkt przerwania prawym przyciskiem myszy, usuń warunek, wybierz „Rejestruj” i wpisz ten tekst:

```text
{i}: {total}
```

Naciśnij F5. Program się nie zatrzymuje, a panel „Dane wyjściowe” pokazuje wartości z każdego obiegu.

## 6. Zatrzymuj się na wyjątkach {#exceptions}

Debuger zatrzymuje się na wyjątku, którego nikt nie obsługuje, i pokazuje kartę z jego typem i komunikatem. Aby zatrzymywać się także na obsłużonych, włącz „Wstrzymuj przy obsłużonych wyjątkach” w Narzędzia > Opcje > Debugowanie. „Wybierz wyjątki” określa, na których.

## 7. Przeglądaj wątki i zadania {#threads}

Gdy program jest wstrzymany, Widok > Debugowanie ma do tego panele: „Stosy równoległe” rysują wywołania wszystkich wątków na jednym obrazie, „Zadania” wymieniają niezakończone prace asynchroniczne, a „Wątki” pozwalają przełączyć się na wątek lub go zamrozić.

## 8. Zmieniaj kod podczas działania {#hot-reload}

Zatrzymaj program i zastąp wiersze nad Square tymi:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Naciśnij F5. Następnie zmień n \* n na n + n i wybierz Debugowanie > Zastosuj zmiany Hot Reload. Działający program wypisze nowy wynik.

## 9. Debuguj program, który już działa {#attach}

Debugowanie > Dołącz do procesu łączy się z działającym programem .NET, a „Odłącz” pozwala mu działać dalej. Debugowanie > Zapisz zrzut jako zachowuje stan wstrzymanego programu w pliku, który później otwiera „Debuguj zrzut pamięci”.

## 10. Co dalej {#more}

Podręcznik opisuje wszystkie okna i polecenia debugera.

[Otwórz podręcznik](../debugging.md)
