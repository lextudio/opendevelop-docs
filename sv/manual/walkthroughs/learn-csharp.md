<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Lär dig C#

Skriv ett litet program, kör det och följ det steg för steg.

Det här är genomgången **Lär dig C#** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort.

## 1. Skapa ett konsolprogram {#create}

Välj "Console App", ange ett namn och skapa lösningen.

Knapp i IDE:n: **Ny lösning**

## 2. Skriv dina första rader {#write}

Öppna Program.cs från panelen "Projekt" och ersätt texten med de här raderna:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Kör programmet {#run}

Tryck på F5. Programmet frågar efter ditt namn i panelen "Terminal". Klicka där, skriv ditt namn och tryck på Retur.

Knapp i IDE:n: **Starta felsökning**

## 4. Upprepa något {#loop}

Lägg till en loop i slutet och tryck på F5 igen:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Ändra 3 till ett annat tal och se vad som händer. Markera sedan steget som klart.

## 5. Se programmet arbeta {#breakpoint}

Klicka i marginalen till vänster om raden i loopen för att sätta en brytpunkt och tryck på F5. Programmet stannar där. Peka på i eller name för att se värdet och tryck på F5 för att fortsätta.

## 6. Lär dig mer {#more}

Microsofts rundtur i C# förklarar språket steg för steg. Du kan prova exemplen i det här projektet.

[Öppna rundturen i C#](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Läs mer {#read-more}

- [Ditt första projekt](../first-project.md)
- [Felsökning](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
