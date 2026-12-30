<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Naucz się C#

Napisz mały program, uruchom go i obserwuj krok po kroku.

To jest przewodnik **Naucz się C#** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano.

## 1. Utwórz program konsolowy {#create}

Wybierz „Aplikacja konsoli” (Console App), podaj nazwę i utwórz rozwiązanie.

Przycisk w środowisku IDE: **Nowe rozwiązanie**

## 2. Napisz pierwsze wiersze {#write}

Otwórz Program.cs z panelu „Projekty” i zastąp jego tekst tymi wierszami:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Uruchom program {#run}

Naciśnij F5. Program zapyta o imię w panelu „Terminal”. Kliknij tam, wpisz imię i naciśnij Enter.

Przycisk w środowisku IDE: **Rozpocznij debugowanie**

## 4. Powtórz coś {#loop}

Dodaj na końcu pętlę i ponownie naciśnij F5:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Zmień 3 na inną liczbę i zobacz, co się stanie. Następnie oznacz ten krok jako wykonany.

## 5. Obserwuj pracę programu {#breakpoint}

Kliknij margines po lewej stronie wiersza w pętli, aby ustawić punkt przerwania, i naciśnij F5. Program zatrzyma się w tym miejscu. Wskaż i lub name, aby zobaczyć wartość, i naciśnij F5, aby kontynuować.

## 6. Ucz się dalej {#more}

Przewodnik po C# firmy Microsoft objaśnia język krok po kroku. Przykłady możesz wypróbować w tym projekcie.

[Otwórz przewodnik po C#](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Więcej informacji {#read-more}

- [Twój pierwszy projekt](../first-project.md)
- [Debugowanie](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
