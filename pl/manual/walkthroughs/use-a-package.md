<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Użyj pakietu NuGet

Znajdź bibliotekę napisaną przez innych, dodaj ją do swojego programu i użyj jej.

To jest przewodnik **Użyj pakietu NuGet** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano.

## 1. Utwórz program {#create}

Wybierz Plik > Nowy > Rozwiązanie. W oknie wybierz „Aplikacja konsoli” (Console App), podaj nazwę i utwórz rozwiązanie.

## 2. Dodaj pakiet {#add}

Wyszukaj Humanizer.Core na karcie „Dostępne” i zaznacz wiersz „Humanizer Locale (en)”. Po prawej stronie widać identyfikator Humanizer.Core, autora pakietu i jego licencję. Wybierz „Dodaj” w tym wierszu.

Przycisk w środowisku IDE: **Zarządzaj pakietami**

## 3. Zobacz, co się zmieniło {#look}

Kliknij projekt prawym przyciskiem myszy i wybierz „Edytuj plik projektu”. Wiersz z PackageReference podaje pakiet i jego wersję. Każdy, kto buduje projekt, otrzymuje ten sam pakiet.

Następnie oznacz ten krok jako wykonany.

## 4. Użyj go {#use}

Zastąp tekst pliku Program.cs (Program.vb) tymi wierszami:

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

Następnie oznacz ten krok jako wykonany.

## 5. Uruchom program {#run}

Naciśnij F5. Program wypisuje "3 hours ago" i "5 cases".

## 6. Aktualizuj go {#update}

„Zarządzaj pakietami” wymienia pakiety projektu na karcie „Zainstalowane”, gdzie możesz je usuwać. Karta „Aktualizacje” pokazuje nowsze wersje.

Następnie oznacz ten krok jako wykonany.

## Więcej informacji {#read-more}

- [NuGet packages](../../../manual/packages.md)
