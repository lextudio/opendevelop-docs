<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Käytä NuGet-pakettia

Etsi muiden kirjoittama kirjasto, lisää se ohjelmaasi ja käytä sitä.

Tämä on IDE:n opastus **Käytä NuGet-pakettia**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt.

## 1. Luo ohjelma {#create}

Valitse Tiedosto > Uusi > Ratkaisu. Valitse ikkunassa "Console App", anna nimi ja luo ratkaisu.

## 2. Lisää paketti {#add}

Etsi Humanizer.Core Saatavilla-välilehdeltä ja valitse rivi "Humanizer Locale (en)". Oikealla näkyvät tunnus Humanizer.Core, paketin kirjoittaja ja lisenssi. Valitse riviltä "Lisää".

Painike IDE:ssä: **Hallitse paketteja**

## 3. Katso, mikä muuttui {#look}

Napsauta projektia hiiren kakkospainikkeella ja valitse "Muokkaa projektitiedostoa". PackageReference-rivi nimeää paketin ja sen version. Jokainen projektin koostava saa saman paketin.

Merkitse sitten tämä vaihe tehdyksi.

## 4. Käytä pakettia {#use}

Korvaa tiedoston Program.cs (Program.vb) teksti näillä riveillä:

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

Merkitse sitten tämä vaihe tehdyksi.

## 5. Suorita ohjelma {#run}

Paina F5. Ohjelma tulostaa "3 hours ago" ja "5 cases".

## 6. Pidä se ajan tasalla {#update}

"Hallitse paketteja" luettelee projektin paketit Asennetut-välilehdellä, jossa voit myös poistaa paketin. Päivitykset-välilehti näyttää uudemmat versiot.

Merkitse sitten tämä vaihe tehdyksi.

## Lue lisää {#read-more}

- [NuGet packages](../../../manual/packages.md)
