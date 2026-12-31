---
title: 'Kör och felsök en enda C#-fil utan projekt'
description: Öppna en .cs-fil, tryck på F5 så körs den med brytpunkter. Inget projekt behövs. Med fönstren C# Interactive och F# Interactive, på Windows, macOS och Linux.
---

# C#-filer utan projekt

För ett litet verktyg eller ett snabbt test behöver du varken lösning eller projekt. Öppna en `.cs`-fil i OpenDevelop och tryck på F5. Programmet startar och stannar vid dina brytpunkter.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Den här sidan handlar om 6.0.0 och senare.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [C# i en enda fil](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Kör och felsök en fil {#run}

Öppna filens mapp och sedan filen.

| För att göra detta | Tryck på |
|---|---|
| Felsöka filen, med brytpunkter och variabler | F5 |
| Köra den i panelen **Terminal** | Ctrl+F5 (Alt+F5 på macOS) |

Filen behöver toppnivåinstruktioner eller en statisk `Main`-metod, och inget C#-projekt i sin mapp eller en mapp ovanför. Den körs på samma sätt som `dotnet run` kör en fil, så du behöver .NET SDK 10 eller senare.

### Ge den argument {#arguments}

Välj **Felsök > Startinställningar för filbaserad app**. OpenDevelop skriver en fil bredvid ditt program, till exempel `hello.run.json` för `hello.cs`, och öppnar den. Skriv argumenten i `commandLineArgs`. Både F5 och Ctrl+F5 använder dem, och det gör även `dotnet run`.

### Utan mapp {#no-folder}

Utan någon öppen mapp, eller medan en lösning är öppen, högerklickar du i redigeraren och väljer **Felsök filbaserad app** eller **Kör filbaserad app**.

## Prova några rader {#interactive}

**Visa > C# Interactive** och **Visa > F# Interactive** öppnar ett fönster som kör kod när du matar in den. Du kan också stanna kvar i din fil: tryck på **Alt+Enter**, så körs raden med insättningspunkten i fönstret. Tryck igen för nästa rad.

```text
> var a = 20;
> a + 1
21
```

[C# och F# Interactive](../manual/interactive.md) beskriver kommandona.

## Vilket ska man använda {#choose}

| Du vill | Använd |
|---|---|
| Prova ett uttryck eller några rader | C# eller F# Interactive |
| Skriva ett litet program och stanna vid brytpunkter | En `.cs`-fil och F5 |
| Arbeta med flera filer, tester eller ett användargränssnitt | [Ett projekt](../manual/first-project.md) |

När en fil växer ur sig själv väljer du **Bygg > Konvertera filbaserad app till projekt**. OpenDevelop skriver ett projekt i en mapp bredvid filen och behåller filen.

## Bra att veta {#good-to-know}

- C# Interactive känner inte till ditt projekt eller dess paket.
- F# har det interaktiva fönstret, men en ensam F#-fil startar inte med F5.
- Jag provade programmet ovan med en brytpunkt och ett argument, och båda de interaktiva fönstren, på macOS med Apple silicon, genom utvecklingsmiljöns automatisering. Jag har inte provat Windows och Linux.

[Filbaserade C#-appar](../manual/projects.md#file-based-apps) i handboken har detaljerna. Härnäst: [installera OpenDevelop](../manual/installation.md).
