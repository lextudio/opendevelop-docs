<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Ditt första konsolprogram

Skriv ett spel där man gissar ett tal, spela det och titta inuti.

Det här är genomgången **Ditt första konsolprogram** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort.

## 1. Skapa ett konsolprogram {#create}

Välj "Console App", ange ett namn och skapa lösningen.

Knapp i IDE:n: **Ny lösning**

## 2. Skriv spelet {#write}

Öppna Program.cs från panelen "Projekt" och ersätt texten med de här raderna:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Ett tal från 1 till 10: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "För litet" : guess > secret ? "För stort" : "Rätt!");
}
```

## 3. Kör programmet {#run}

Tryck på F5. Programmet frågar efter ett tal i panelen "Terminal". Klicka där, skriv ett tal och tryck på Retur tills det är rätt.

Knapp i IDE:n: **Starta felsökning**

## 4. Stanna vid en brytpunkt {#breakpoint}

Klicka i marginalen till vänster om raden med int.TryParse för att sätta en brytpunkt och tryck på F5. Programmet stannar på den raden. Peka på secret så vet du talet innan du gissar. F5 fortsätter, F10 går till nästa rad.

## Läs mer {#read-more}

- [Ditt första projekt](../first-project.md)
- [Felsökning](../debugging.md)
