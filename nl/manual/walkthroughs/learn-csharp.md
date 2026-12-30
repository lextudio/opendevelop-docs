<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# C# leren

Schrijf een klein programma, voer het uit en volg het stap voor stap.

Dit is de rondleiding **C# leren** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan.

## 1. Een consoleprogramma maken {#create}

Kies "Console App", voer een naam in en maak de oplossing.

Knop in de IDE: **Nieuwe oplossing**

## 2. Uw eerste regels schrijven {#write}

Open Program.cs vanuit het venster "Projecten" en vervang de tekst door deze regels:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Het programma uitvoeren {#run}

Druk op F5. Het programma vraagt uw naam in het venster "Terminal". Klik daar, typ uw naam en druk op Enter.

Knop in de IDE: **Foutopsporing starten**

## 4. Iets herhalen {#loop}

Voeg aan het eind een lus toe en druk opnieuw op F5:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Verander de 3 in een ander getal en kijk wat er gebeurt. Markeer deze stap daarna als voltooid.

## 5. Het programma aan het werk zien {#breakpoint}

Klik in de marge links van de regel in de lus om een onderbrekingspunt in te stellen en druk op F5. Het programma stopt daar. Wijs i of name aan om de waarde te zien en druk op F5 om door te gaan.

## 6. Verder leren {#more}

De rondleiding door C# van Microsoft legt de taal stap voor stap uit. U kunt de voorbeelden in dit project proberen.

[De rondleiding door C# openen](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Meer lezen {#read-more}

- [Uw eerste project](../first-project.md)
- [Foutopsporing](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
