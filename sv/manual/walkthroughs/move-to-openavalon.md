<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Kör ett WPF- eller Windows Forms-program på alla system

Flytta ett program från Microsofts WPF eller Windows Forms till OpenAvalon. För många program handlar det om en enda rad.

Det här är genomgången **Kör ett WPF- eller Windows Forms-program på alla system** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Förbered programmet {#prepare}

Committa ditt arbete så att du kan gå tillbaka. Projektet måste vara i SDK-stil och ha .NET 10 eller .NET 11 som mål. Uppgradera ett äldre program på Windows först och kontrollera att det fortfarande fungerar. Markera sedan steget som klart.

## 2. Ändra en rad {#line}

Öppna lösningen. Högerklicka på projektet i panelen "Projekt" och välj "Redigera projektfil". Ersätt den första raden med den här, ändra inget annat och spara filen:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.245">
```

## 3. Bygg projektet {#build}

Tryck på Ctrl+Skift+B. Det första bygget laddar ned OpenAvalon. Din XAML och din kod förblir som de är. Om bygget rapporterar ett fel kan du slå upp det i guiden i det sista steget. Markera sedan steget som klart.

## 4. Titta på designen {#design}

Öppna ett fönster eller ett formulär. Designvyn visar det, även på macOS och Linux. Markera sedan steget som klart.

## 5. Kör programmet {#run}

Tryck på F5 och prova varje fönster. Prova även programmet på ett annat system om du kan.

Knapp i IDE:n: **Starta felsökning**

## 6. Gå vidare {#more}

Guiden tar upp det som kräver mer arbete, till exempel anrop till själva Windows och kontroller från andra företag.

[Öppna guiden](../../ui-framework/migrating.md)

## Läs mer {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
