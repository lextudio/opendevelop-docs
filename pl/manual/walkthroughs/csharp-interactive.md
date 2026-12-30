<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Wypróbuj C# od razu

Uruchamiaj pojedyncze wiersze C# bez projektu i wysyłaj kod z pliku.

To jest przewodnik **Wypróbuj C# od razu** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Otwórz C# Interactive {#open}

C# Interactive otwiera się w panelu „Terminal” i wykonuje każdy wiersz zaraz po wpisaniu.

Przycisk w środowisku IDE: **C# Interactive**

## 2. Obejrzyj wartości {#values}

Wpisz te wiersze i po każdym naciśnij Enter:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

Drugi wiersz pokazuje 55. Bez średnika na końcu C# Interactive pokazuje wartość wiersza.

Następnie oznacz ten krok jako wykonany.

## 3. Napisz funkcję {#function}

Wpisz te wiersze. Niedokończony wpis jest kontynuowany w następnym wierszu:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

Ostatni wiersz pokazuje "cba". To, co zdefiniujesz, pozostaje dostępne dla następnych wierszy.

Następnie oznacz ten krok jako wykonany.

## 4. Wyślij kod z pliku {#send}

Otwórz plik C#, zaznacz kilka wierszy i naciśnij Alt+Enter. C# Interactive je wykona. Nie zna jednak innych plików projektu ani jego pakietów.

Następnie oznacz ten krok jako wykonany.

## 5. Poznaj polecenia {#commands}

\#help wyświetla listę poleceń, #reset zapomina wszystko, Tab uzupełnia nazwę, Alt+Up przywraca wcześniejszy wpis, a Ctrl+C zatrzymuje kod, który działa zbyt długo.

Następnie oznacz ten krok jako wykonany.

## Więcej informacji {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
