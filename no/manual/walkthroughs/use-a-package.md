<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Bruk en NuGet-pakke

Finn et bibliotek som andre har skrevet, legg det til i programmet ditt og bruk det.

Dette er gjennomgangen **Bruk en NuGet-pakke** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort.

## 1. Opprett et program {#create}

Velg "Fil > Ny > Løsning". I vinduet velger du "Console App", skriver inn et navn og oppretter løsningen.

## 2. Legg til en pakke {#add}

Søk etter Humanizer.Core på fanen "Tilgjengelige" og merk raden "Humanizer Locale (en)". Høyre side viser ID-en Humanizer.Core, hvem som har skrevet pakken, og hvilken lisens den har. Velg "Legg til" på raden.

Knapp i IDE-en: **Administrer pakker**

## 3. Se hva som er endret {#look}

Høyreklikk på prosjektet og velg "Rediger prosjektfil". En linje med PackageReference oppgir pakken og versjonen. Alle som bygger prosjektet, får den samme pakken.

Merk deretter trinnet som fullført.

## 4. Bruk pakken {#use}

Erstatt teksten i Program.cs (Program.vb) med disse linjene:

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

Merk deretter trinnet som fullført.

## 5. Kjør programmet {#run}

Trykk på F5. Programmet skriver ut "3 hours ago" og "5 cases".

## 6. Hold pakken oppdatert {#update}

"Administrer pakker" viser pakkene i prosjektet på fanen "Installerte". Der kan du også fjerne en pakke. Fanen "Oppdateringer" viser nyere versjoner.

Merk deretter trinnet som fullført.

## Les mer {#read-more}

- [NuGet packages](../../../manual/packages.md)
