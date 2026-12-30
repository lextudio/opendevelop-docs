<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Gebruik een NuGet-pakket

Zoek een bibliotheek die anderen hebben geschreven, voeg die toe aan uw programma en gebruik haar.

Dit is de rondleiding **Gebruik een NuGet-pakket** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan.

## 1. Een programma maken {#create}

Kies "Bestand > Nieuw > Oplossing". Kies in het venster "Console App", voer een naam in en maak de oplossing.

## 2. Een pakket toevoegen {#add}

Zoek op het tabblad "Beschikbaar" naar Humanizer.Core en selecteer de rij "Humanizer Locale (en)". Rechts ziet u de id Humanizer.Core, wie het pakket heeft geschreven en welke licentie het heeft. Kies "Toevoegen" in de rij.

Knop in de IDE: **Pakketten beheren**

## 3. Zien wat er is veranderd {#look}

Klik met de rechtermuisknop op het project en kies "Projectbestand bewerken". Een regel met PackageReference noemt het pakket en de versie. Iedereen die het project bouwt, krijgt hetzelfde pakket.

Markeer deze stap daarna als voltooid.

## 4. Het pakket gebruiken {#use}

Vervang de tekst van Program.cs (Program.vb) door deze regels:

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

Markeer deze stap daarna als voltooid.

## 5. Het programma uitvoeren {#run}

Druk op F5. Het programma toont "3 hours ago" en "5 cases".

## 6. Het pakket actueel houden {#update}

"Pakketten beheren" toont op het tabblad "Geïnstalleerd" de pakketten van het project. Daar kunt u er ook een verwijderen. Het tabblad "Updates" toont nieuwere versies.

Markeer deze stap daarna als voltooid.

## Meer lezen {#read-more}

- [NuGet packages](../../../manual/packages.md)
