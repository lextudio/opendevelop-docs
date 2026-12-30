<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Twój pierwszy program konsolowy

Napisz grę w zgadywanie liczby, zagraj w nią i zajrzyj do środka.

To jest przewodnik **Twój pierwszy program konsolowy** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano.

## 1. Utwórz program konsolowy {#create}

Wybierz „Aplikacja konsoli” (Console App), podaj nazwę i utwórz rozwiązanie.

Przycisk w środowisku IDE: **Nowe rozwiązanie**

## 2. Napisz grę {#write}

Otwórz Program.cs z panelu „Projekty” i zastąp jego tekst tymi wierszami:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Liczba od 1 do 10: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Za mała" : guess > secret ? "Za duża" : "Dobrze!");
}
```

## 3. Uruchom program {#run}

Naciśnij F5. Program zapyta o liczbę w panelu „Terminal”. Kliknij tam, wpisz liczbę i naciśnij Enter, aż będzie właściwa.

Przycisk w środowisku IDE: **Rozpocznij debugowanie**

## 4. Zatrzymaj się na punkcie przerwania {#breakpoint}

Kliknij margines po lewej stronie wiersza z int.TryParse, aby ustawić punkt przerwania, i naciśnij F5. Program zatrzyma się w tym wierszu. Wskaż secret, a poznasz liczbę przed zgadywaniem. F5 kontynuuje, F10 przechodzi do następnego wiersza.

## Więcej informacji {#read-more}

- [Twój pierwszy projekt](../first-project.md)
- [Debugowanie](../debugging.md)
