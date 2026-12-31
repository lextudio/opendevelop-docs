---
title: 'Eén C#-bestand zonder project uitvoeren en debuggen'
description: Open één .cs-bestand, druk op F5 en het wordt uitgevoerd met onderbrekingspunten. Geen project nodig. Met vensters voor C# en F# Interactive, op Windows, macOS en Linux.
---

# C#-bestanden zonder project

Voor een klein hulpprogramma of een snelle test hebt u geen oplossing en geen project nodig. Open één `.cs`-bestand in OpenDevelop en druk op F5. Het programma start en stopt op uw onderbrekingspunten.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Deze pagina gaat over 6.0.0 en later.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [C# in één bestand](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Een bestand uitvoeren en debuggen {#run}

Open de map van het bestand en daarna het bestand.

| Om dit te doen | Druk op |
|---|---|
| Het bestand debuggen, met onderbrekingspunten en variabelen | F5 |
| Het uitvoeren in het venster **Terminal** | Ctrl+F5 (Alt+F5 op macOS) |

Het bestand heeft instructies op het hoogste niveau of een statische methode `Main` nodig, en er mag geen C#-project in de map of in een bovenliggende map staan. Het wordt uitgevoerd zoals `dotnet run` een bestand uitvoert, dus u hebt de .NET SDK 10 of later nodig.

### Argumenten meegeven {#arguments}

Kies **Foutopsporing > Startinstellingen van op bestanden gebaseerde app**. OpenDevelop schrijft een bestand naast uw programma, zoals `hello.run.json` voor `hello.cs`, en opent het. Zet de argumenten in `commandLineArgs`. Zowel F5 als Ctrl+F5 gebruiken ze, en `dotnet run` ook.

### Zonder map {#no-folder}

Zonder geopende map, of terwijl een oplossing geopend is, klikt u met de rechtermuisknop in de editor en kiest u **Fouten opsporen in op bestanden gebaseerde app** of **Op bestanden gebaseerde app uitvoeren**.

## Een paar regels uitproberen {#interactive}

**Weergave > C# Interactive** en **Weergave > F# Interactive** openen een venster dat code uitvoert zodra u die invoert. U kunt ook in uw bestand blijven: druk op **Alt+Enter** en de regel van de cursor wordt in het venster uitgevoerd. Druk er nogmaals op voor de volgende regel.

```text
> var a = 20;
> a + 1
21
```

[C# en F# Interactive](../manual/interactive.md) bevat de opdrachten.

## Welke u gebruikt {#choose}

| U wilt | Gebruik |
|---|---|
| Een expressie of een paar regels uitproberen | C# of F# Interactive |
| Een klein programma schrijven en op onderbrekingspunten stoppen | Eén `.cs`-bestand en F5 |
| Werken met meerdere bestanden, tests of een gebruikersinterface | [Een project](../manual/first-project.md) |

Wanneer een bestand te groot wordt, kiest u **Bouwen > Op bestanden gebaseerde app naar project converteren**. OpenDevelop schrijft een project in een map naast het bestand en behoudt het bestand.

## Goed om te weten {#good-to-know}

- C# Interactive kent uw project en de pakketten ervan niet.
- F# heeft het interactieve venster, maar een enkel F#-bestand start niet met F5.
- Ik heb het programma hierboven met een onderbrekingspunt en een argument, en beide interactieve vensters, uitgeprobeerd op macOS met Apple silicon, via de automatisering van de IDE. Windows en Linux heb ik niet uitgeprobeerd.

[Op C#-bestanden gebaseerde apps](../manual/projects.md#file-based-apps) in de handleiding bevat de details. Volgende stap: [OpenDevelop installeren](../manual/installation.md).
