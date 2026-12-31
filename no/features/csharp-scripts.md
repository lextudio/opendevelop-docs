---
title: 'Kjøre og feilsøke én C#-fil uten prosjekt'
description: Åpne én .cs-fil, trykk på F5, og den kjører med stoppunkter. Du trenger ikke noe prosjekt. Med vinduene C# Interactive og F# Interactive, på Windows, macOS og Linux.
---

# C#-filer uten prosjekt

Til et lite verktøy eller en rask test trenger du verken løsning eller prosjekt. Åpne én `.cs`-fil i OpenDevelop og trykk på F5. Programmet starter, og det stopper ved stoppunktene dine.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Denne siden gjelder 6.0.0 og nyere.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [C# i én fil](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Kjøre og feilsøke en fil {#run}

Åpne mappen til filen, og deretter filen.

| For å gjøre dette | Trykk på |
|---|---|
| Feilsøke filen, med stoppunkter og variabler | F5 |
| Kjøre den i panelet **Terminal** | Ctrl+F5 (Alt+F5 på macOS) |

Filen må ha setninger på toppnivå eller en statisk `Main`-metode, og det kan ikke ligge noe C#-prosjekt i mappen eller en mappe over. Den kjører på samme måte som `dotnet run` kjører en fil, så du trenger .NET SDK 10 eller nyere.

### Gi den argumenter {#arguments}

Velg **Feilsøking > Startinnstillinger for filbasert app**. OpenDevelop skriver en fil ved siden av programmet ditt, for eksempel `hello.run.json` for `hello.cs`, og åpner den. Legg argumentene i `commandLineArgs`. Både F5 og Ctrl+F5 bruker dem, og det gjør `dotnet run` også.

### Uten en mappe {#no-folder}

Uten en åpen mappe, eller mens en løsning er åpen, høyreklikker du i redigeringsprogrammet og velger **Feilsøk filbasert app** eller **Kjør filbasert app**.

## Prøve noen linjer {#interactive}

**Vis > C# Interactive** og **Vis > F# Interactive** åpner et vindu som kjører kode etter hvert som du skriver den inn. Du kan også bli i filen din: Trykk på **Alt+Enter**, så kjører linjen med markøren i vinduet. Trykk på nytt for neste linje.

```text
> var a = 20;
> a + 1
21
```

[C# og F# Interactive](../manual/interactive.md) har kommandoene.

## Hvilken du skal bruke {#choose}

| Du vil | Bruk |
|---|---|
| Prøve et uttrykk eller noen linjer | C# eller F# Interactive |
| Skrive et lite program og stoppe ved stoppunkter | Én `.cs`-fil og F5 |
| Arbeide med flere filer, tester eller et brukergrensesnitt | [Et prosjekt](../manual/first-project.md) |

Når en fil vokser ut av seg selv, velger du **Bygg > Konverter filbasert app til prosjekt**. OpenDevelop skriver et prosjekt i en mappe ved siden av filen og beholder filen.

## Greit å vite {#good-to-know}

- C# Interactive kjenner ikke til prosjektet ditt eller pakkene i det.
- F# har det interaktive vinduet, men en enkelt F#-fil starter ikke med F5.
- Jeg prøvde programmet ovenfor med et stoppunkt og et argument, og begge de interaktive vinduene, på macOS med Apple silicon, gjennom automatiseringen i IDE-en. Jeg prøvde ikke Windows og Linux.

[Filbaserte C#-apper](../manual/projects.md#file-based-apps) i brukerhåndboken har detaljene. Neste: [installer OpenDevelop](../manual/installation.md).
