<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Opi C#

Kirjoita pieni ohjelma, suorita se ja seuraa sitä vaihe vaiheelta.

Tämä on IDE:n opastus **Opi C#**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt.

## 1. Luo konsoliohjelma {#create}

Valitse "Console App", anna nimi ja luo ratkaisu.

Painike IDE:ssä: **Uusi ratkaisu**

## 2. Kirjoita ensimmäiset rivit {#write}

Avaa Program.cs Projektit-paneelista ja korvaa sen teksti näillä riveillä:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Suorita ohjelma {#run}

Paina F5. Ohjelma kysyy nimeäsi Terminaali-paneelissa. Napsauta sitä, kirjoita nimesi ja paina Enter.

Painike IDE:ssä: **Aloita virheenkorjaus**

## 4. Toista jotakin {#loop}

Lisää loppuun silmukka ja paina uudelleen F5:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Vaihda 3 toiseksi luvuksi ja katso, mitä tapahtuu. Merkitse sitten tämä vaihe tehdyksi.

## 5. Seuraa ohjelman toimintaa {#breakpoint}

Aseta keskeytyskohta napsauttamalla marginaalia silmukan rivin vasemmalla puolella ja paina F5. Ohjelma pysähtyy siihen. Vie osoitin kohtaan i tai name nähdäksesi sen arvon ja jatka painamalla F5.

## 6. Jatka oppimista {#more}

Microsoftin C#-esittely selittää kielen vaihe vaiheelta. Voit kokeilla sen esimerkkejä tässä projektissa.

[Avaa C#-esittely](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Lue lisää {#read-more}

- [Ensimmäinen projektisi](../first-project.md)
- [Virheenkorjaus](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
